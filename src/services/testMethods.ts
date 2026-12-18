import { cloud as cloudClient, cloudErrorMessage, rpcWithRetry } from './cloud';

export type TestMethodMediaKind = 'image' | 'document' | 'video';

export interface TestMethodMedia {
  id: string;
  nodeId: string;
  kind: TestMethodMediaKind;
  storagePath: string;
  fileName: string;
  mimeType: string;
  sizeBytes: number;
  uploadedBy: string;
  createdAt: string;
  updatedAt: string | null;
}

interface MediaUploadTicket {
  nodeId: string;
  kind: TestMethodMediaKind;
  fileName: string;
  mimeType: string;
  sizeBytes: number;
  storagePath: string;
  signedUrl: string;
  token: string;
}

export interface TestMethodDoc {
  nodeId: string;
  summary: string;
  equipment: string;
  environment: string;
  steps: string;
  dataProcessing: string;
  notes: string;
  updatedAt?: string | null;
}

function unwrap<T>(result: { data: T | null; error: unknown }): T {
  if (result.error) throw result.error;
  if (result.data === null || result.data === undefined) throw new Error('云端返回空结果');
  return result.data;
}

export async function fetchTestMethodDoc(token: string, nodeId: string): Promise<TestMethodDoc> {
  const result = unwrap(
    await rpcWithRetry('app_get_test_method_doc', {
      p_token: token,
      p_node_id: nodeId
    })
  ) as Record<string, unknown>;
  return {
    nodeId: String(result.nodeId ?? nodeId),
    summary: String(result.summary ?? ''),
    equipment: String(result.equipment ?? ''),
    environment: String(result.environment ?? ''),
    steps: String(result.steps ?? ''),
    dataProcessing: String(result.dataProcessing ?? ''),
    notes: String(result.notes ?? ''),
    updatedAt: result.updatedAt ? String(result.updatedAt) : null
  };
}

export async function saveTestMethodDoc(
  token: string,
  nodeId: string,
  doc: Omit<TestMethodDoc, 'nodeId' | 'updatedAt'>
): Promise<TestMethodDoc> {
  const result = unwrap(
    await rpcWithRetry('app_save_test_method_doc', {
      p_token: token,
      p_node_id: nodeId,
      p_content: doc as unknown as Record<string, unknown>
    })
  ) as Record<string, unknown>;
  return {
    nodeId: String(result.nodeId ?? nodeId),
    summary: String(result.summary ?? ''),
    equipment: String(result.equipment ?? ''),
    environment: String(result.environment ?? ''),
    steps: String(result.steps ?? ''),
    dataProcessing: String(result.dataProcessing ?? ''),
    notes: String(result.notes ?? ''),
    updatedAt: result.updatedAt ? String(result.updatedAt) : null
  };
}

function normalizeMedia(raw: Record<string, unknown>): TestMethodMedia {
  return {
    id: String(raw.id),
    nodeId: String(raw.nodeId),
    kind: String(raw.kind) as TestMethodMediaKind,
    storagePath: String(raw.storagePath),
    fileName: String(raw.fileName),
    mimeType: String(raw.mimeType ?? ''),
    sizeBytes: Number(raw.sizeBytes ?? 0),
    uploadedBy: String(raw.uploadedBy),
    createdAt: String(raw.createdAt ?? ''),
    updatedAt: raw.updatedAt ? String(raw.updatedAt) : null
  };
}

export async function listTestMethodMedia(token: string, nodeId: string): Promise<TestMethodMedia[]> {
  const result = unwrap(
    await rpcWithRetry('app_list_test_method_media', {
      p_token: token,
      p_node_id: nodeId
    })
  );
  return Array.isArray(result)
    ? result.map(item => normalizeMedia(item as Record<string, unknown>))
    : [];
}

async function mediaServerRequest<T>(token: string, path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(path, {
    ...init,
    headers: {
      'Content-Type': 'application/json',
      'X-App-Token': token,
      Authorization: `Bearer ${token}`,
      ...(init?.headers ?? {})
    }
  });
  const payload = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error((payload as { error?: string })?.error || `请求失败（HTTP ${response.status}）`);
  }
  return payload as T;
}

async function uploadToTicket(
  token: string,
  input: {
    nodeId: string;
    kind: TestMethodMediaKind;
    file: File;
  }
): Promise<MediaUploadTicket> {
  const ticket = await mediaServerRequest<MediaUploadTicket>(token, '/api/test-method-media/sign-upload', {
    method: 'POST',
    body: JSON.stringify({
      nodeId: input.nodeId,
      kind: input.kind,
      fileName: input.file.name,
      mimeType: input.file.type,
      sizeBytes: input.file.size
    })
  });

  const uploadResult = await cloudClient.storage.uploadToSignedUrl(
    ticket.storagePath,
    ticket.token,
    input.file,
    {
      contentType: ticket.mimeType,
      cacheControl: '3600'
    }
  );
  if (uploadResult.error) {
    throw new Error(uploadResult.error.message || '文件上传失败');
  }
  return ticket;
}

function ticketFilePayload(ticket: MediaUploadTicket) {
  return {
    kind: ticket.kind,
    storagePath: ticket.storagePath,
    fileName: ticket.fileName,
    mimeType: ticket.mimeType,
    sizeBytes: ticket.sizeBytes
  };
}

export async function uploadTestMethodMedia(
  token: string,
  input: {
    nodeId: string;
    kind: TestMethodMediaKind;
    file: File;
  }
): Promise<TestMethodMedia> {
  const ticket = await uploadToTicket(token, input);
  const committed = await mediaServerRequest<{ media: Record<string, unknown> }>(
    token,
    '/api/test-method-media',
    {
      method: 'POST',
      body: JSON.stringify({ nodeId: ticket.nodeId, ...ticketFilePayload(ticket) })
    }
  );
  return normalizeMedia(committed.media);
}

export async function replaceTestMethodMedia(
  token: string,
  media: TestMethodMedia,
  file: File
): Promise<TestMethodMedia> {
  const ticket = await uploadToTicket(token, { nodeId: media.nodeId, kind: media.kind, file });
  const updated = await mediaServerRequest<{ media: Record<string, unknown> }>(
    token,
    `/api/test-method-media/${encodeURIComponent(media.id)}`,
    {
      method: 'PUT',
      body: JSON.stringify(ticketFilePayload(ticket))
    }
  );
  return normalizeMedia(updated.media);
}

export async function getTestMethodMediaUrl(
  token: string,
  mediaId: string
): Promise<{ url: string; expiresIn: number }> {
  return mediaServerRequest(token, `/api/test-method-media/${encodeURIComponent(mediaId)}/url`, {
    method: 'POST',
    body: JSON.stringify({})
  });
}

export async function deleteTestMethodMedia(token: string, mediaId: string): Promise<void> {
  await mediaServerRequest(token, `/api/test-method-media/${encodeURIComponent(mediaId)}`, {
    method: 'DELETE'
  });
}

export function testMethodErrorMessage(error: unknown, fallback = '测试方法加载失败'): string {
  return cloudErrorMessage(error, fallback);
}
