import { randomUUID } from 'node:crypto';
import { basename } from 'node:path';
import { fetchAppUser } from './authService.mjs';
import {
  getPlatformSession,
  platformCloud,
  platformDbRpc,
} from './platformSession.mjs';

export class HttpError extends Error {
  constructor(status, message) {
    super(message);
    this.status = status;
  }
}

const LIMITS = {
  image: 20 * 1024 * 1024,
  document: 100 * 1024 * 1024,
  video: 500 * 1024 * 1024,
};

const IMAGE_TYPES = new Set(['image/png', 'image/jpeg', 'image/webp', 'image/gif']);
const VIDEO_TYPES = new Set(['video/mp4', 'video/webm', 'video/quicktime', 'video/x-matroska', 'video/ogg']);
const DOCUMENT_TYPES = new Set([
  'application/pdf',
  'application/msword',
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  'application/vnd.ms-excel',
  'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
  'application/vnd.ms-powerpoint',
  'application/vnd.openxmlformats-officedocument.presentationml.presentation',
  'text/plain',
  'text/csv',
  'application/zip',
]);

async function requireTestMethodUser(token) {
  const user = await fetchAppUser(token);
  if (!user?.id) throw new HttpError(401, '登录状态已过期');
  if (user.role !== 'admin' && user.permissions?.test_method !== true) {
    throw new HttpError(403, '当前账号没有测试方法权限');
  }
  return user;
}

async function requirePlatformSession() {
  const session = await getPlatformSession();
  if (!session) throw new HttpError(503, '云存储尚未连接，请管理员在系统管理中完成云存储授权');
  return session;
}

function safeNodeId(value) {
  return String(value ?? '').replace(/[^a-zA-Z0-9._-]/g, '_').slice(0, 160) || 'unknown';
}

function safeFileName(value) {
  return basename(String(value ?? 'file'))
    .replace(/[\\/:*?"<>|\u0000-\u001f]/g, '_')
    .slice(0, 120) || 'file';
}

function validateUpload(body) {
  const kind = String(body.kind ?? '');
  if (!['image', 'document', 'video'].includes(kind)) throw new HttpError(400, '附件类型无效');
  const mimeType = String(body.mimeType ?? '').toLowerCase();
  const allowed = kind === 'image' ? IMAGE_TYPES : kind === 'video' ? VIDEO_TYPES : DOCUMENT_TYPES;
  if (!allowed.has(mimeType)) throw new HttpError(400, `不支持的${kind}文件类型：${mimeType || '未知'}`);
  const sizeBytes = Number(body.sizeBytes ?? 0);
  if (!Number.isFinite(sizeBytes) || sizeBytes <= 0) throw new HttpError(400, '文件大小无效');
  if (sizeBytes > LIMITS[kind]) {
    throw new HttpError(413, `文件过大，${kind} 最大 ${Math.round(LIMITS[kind] / 1024 / 1024)}MB`);
  }
  if (!String(body.nodeId ?? '').trim()) throw new HttpError(400, '缺少测试项ID');
  return { kind, mimeType, sizeBytes, nodeId: String(body.nodeId).trim() };
}

export async function createMediaUploadTicket(token, body) {
  await requireTestMethodUser(token);
  const platformUser = await requirePlatformSession();
  const { kind, mimeType, sizeBytes, nodeId } = validateUpload(body);
  const fileName = safeFileName(body.fileName);
  const relativePath = `test-methods/${safeNodeId(nodeId)}/${randomUUID()}-${fileName}`;
  const objectPath = platformCloud().storage.sharedPath(platformUser.user.id, relativePath);
  const result = await platformCloud().storage.createSignedUploadUrl(objectPath, { upsert: false });
  if (result.error || !result.data) {
    throw new HttpError(502, result.error?.message || '创建云存储上传签名失败');
  }
  return {
    nodeId,
    kind,
    fileName,
    mimeType,
    sizeBytes,
    storagePath: result.data.path,
    signedUrl: result.data.signedUrl,
    token: result.data.token,
  };
}

export async function commitMedia(token, body) {
  await requireTestMethodUser(token);
  const platformUser = await requirePlatformSession();
  const storagePath = String(body.storagePath ?? '');
  if (!storagePath.startsWith(`shared/${platformUser.user.id}/test-methods/`)) {
    throw new HttpError(403, '附件存储路径无效');
  }
  const exists = await platformCloud().storage.exists(storagePath);
  if (exists.error || exists.data !== true) {
    throw new HttpError(400, '云端文件尚未上传成功，请重试');
  }
  return platformDbRpc('app_add_test_method_media', {
    p_token: token,
    p_node_id: String(body.nodeId ?? ''),
    p_kind: String(body.kind ?? ''),
    p_storage_path: storagePath,
    p_file_name: String(body.fileName ?? ''),
    p_mime_type: String(body.mimeType ?? ''),
    p_size_bytes: Number(body.sizeBytes ?? 0),
  });
}

export async function getMediaSignedUrl(token, mediaId) {
  await requireTestMethodUser(token);
  await requirePlatformSession();
  const media = await platformDbRpc('app_get_test_method_media', {
    p_token: token,
    p_media_id: mediaId,
  });
  const signed = await platformCloud().storage.createSignedUrl(media.storagePath, 600);
  if (signed.error || !signed.data?.signedUrl) {
    throw new HttpError(502, signed.error?.message || '生成附件访问链接失败');
  }
  return { url: signed.data.signedUrl, expiresIn: 600 };
}

export async function replaceMedia(token, mediaId, body) {
  await requireTestMethodUser(token);
  const platformUser = await requirePlatformSession();
  const existing = await platformDbRpc('app_get_test_method_media', {
    p_token: token,
    p_media_id: mediaId,
  });
  const storagePath = String(body.storagePath ?? '');
  if (!storagePath.startsWith(`shared/${platformUser.user.id}/test-methods/`)) {
    throw new HttpError(403, '附件存储路径无效');
  }
  if (body.kind && body.kind !== existing.kind) {
    throw new HttpError(400, '替换文件类型需与原附件一致；如类型传错请删除后重新上传');
  }
  if (!String(body.fileName ?? '').trim()) throw new HttpError(400, '缺少文件名');
  const mimeType = String(body.mimeType ?? '').toLowerCase();
  validateUpload({
    kind: existing.kind,
    mimeType,
    sizeBytes: body.sizeBytes,
    nodeId: existing.nodeId,
  });
  const exists = await platformCloud().storage.exists(storagePath);
  if (exists.error || exists.data !== true) {
    throw new HttpError(400, '云端文件尚未上传成功，请重试');
  }
  const updated = await platformDbRpc('app_replace_test_method_media', {
    p_token: token,
    p_media_id: mediaId,
    p_storage_path: storagePath,
    p_file_name: safeFileName(body.fileName),
    p_mime_type: mimeType,
    p_size_bytes: Number(body.sizeBytes ?? 0),
  }).catch(error => {
    void platformCloud().storage.remove([storagePath]).catch(() => undefined);
    throw error;
  });
  try {
    if (existing.storagePath && existing.storagePath !== storagePath && await getPlatformSession()) {
      await platformCloud().storage.remove([existing.storagePath]);
    }
  } catch {
    // 元数据已替换；旧对象清理失败不阻断用户操作
  }
  return updated;
}

export async function removeMedia(token, mediaId) {
  await requireTestMethodUser(token);
  const media = await platformDbRpc('app_delete_test_method_media', {
    p_token: token,
    p_media_id: mediaId,
  });
  try {
    if (await getPlatformSession()) {
      await platformCloud().storage.remove([media.storagePath]);
    }
  } catch {
    // 元数据已删除；对象存储清理失败不阻断用户操作
  }
  return { ok: true };
}
