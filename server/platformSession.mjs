import { createCipheriv, createDecipheriv, createHash, randomBytes } from 'node:crypto';
import { createWorkBuddyCloud } from '@tencent-ai/workbuddy-cloud-sdk';
import { CLOUD_ENDPOINT, CLOUD_OAUTH_RELAY, CLOUD_PUBLISHABLE_KEY } from './config.mjs';
import { AI_SERVER_SECRET } from './secrets.mjs';

const SESSION_ID = 'workbuddy';
const SESSION_KEY = `workbuddy-cloud.session.${CLOUD_PUBLISHABLE_KEY}`;
let cachedSession = null;
let cachedUpdatedAt = null;
let baseCloud = null;
let storageCloud = null;

function cryptoKey() {
  return createHash('sha256').update(`platform-session:${AI_SERVER_SECRET}`).digest();
}

function encryptText(value) {
  const iv = randomBytes(12);
  const cipher = createCipheriv('aes-256-gcm', cryptoKey(), iv);
  const encrypted = Buffer.concat([cipher.update(value, 'utf8'), cipher.final()]);
  return [iv, cipher.getAuthTag(), encrypted].map(item => item.toString('base64url')).join('.');
}

function decryptText(value) {
  const [iv, tag, encrypted] = String(value).split('.').map(item => Buffer.from(item, 'base64url'));
  const decipher = createDecipheriv('aes-256-gcm', cryptoKey(), iv);
  decipher.setAuthTag(tag);
  return Buffer.concat([decipher.update(encrypted), decipher.final()]).toString('utf8');
}

function getBaseCloud() {
  if (!baseCloud) {
    baseCloud = createWorkBuddyCloud({
      endpoint: CLOUD_ENDPOINT,
      oauthRelayBaseUrl: CLOUD_OAUTH_RELAY,
      publishableKey: CLOUD_PUBLISHABLE_KEY,
    });
  }
  return baseCloud;
}

async function rpc(name, params) {
  const result = await getBaseCloud().database.rpc(name, params);
  if (result.error) {
    const raw = result.error;
    throw new Error(raw?.message || raw?.error?.message || '云服务请求失败');
  }
  return result.data;
}

export { rpc as platformDbRpc };

function validSession(session) {
  return session
    && typeof session === 'object'
    && typeof session.accessToken === 'string'
    && session.accessToken.length > 20
    && typeof session.refreshToken === 'string'
    && session.refreshToken.length > 10
    && Number.isFinite(session.expiresAt)
    && session.user
    && typeof session.user === 'object';
}

export const serverSessionStorage = {
  getItem(key) {
    if (key !== SESSION_KEY) return null;
    return cachedSession ? JSON.stringify(cachedSession) : null;
  },
  setItem(key, value) {
    if (key !== SESSION_KEY) return;
    try {
      const session = JSON.parse(value);
      if (!validSession(session)) return;
      cachedSession = session;
      cachedUpdatedAt = new Date().toISOString();
      void rpc('app_platform_session_put', {
        p_server_secret: AI_SERVER_SECRET,
        p_session_enc: encryptText(JSON.stringify(session)),
      }).catch(() => undefined);
    } catch {
      // 忽略 SDK 写入的异常值
    }
  },
  removeItem(key) {
    if (key !== SESSION_KEY) return;
    cachedSession = null;
    cachedUpdatedAt = null;
    void rpc('app_platform_session_delete', { p_server_secret: AI_SERVER_SECRET }).catch(() => undefined);
  },
};

export async function loadStoredPlatformSession() {
  try {
    const result = await rpc('app_platform_session_get', { p_server_secret: AI_SERVER_SECRET });
    if (!result?.linked || !result.sessionEnc) {
      cachedSession = null;
      cachedUpdatedAt = null;
      return null;
    }
    cachedSession = JSON.parse(decryptText(result.sessionEnc));
    cachedUpdatedAt = result.updatedAt ?? null;
    return cachedSession;
  } catch {
    cachedSession = null;
    cachedUpdatedAt = null;
    return null;
  }
}

export async function savePlatformSession(session) {
  if (!validSession(session)) throw new Error('平台登录会话无效');
  const now = new Date().toISOString();
  await rpc('app_platform_session_put', {
    p_server_secret: AI_SERVER_SECRET,
    p_session_enc: encryptText(JSON.stringify(session)),
  });
  cachedSession = session;
  cachedUpdatedAt = now;
}

export async function clearPlatformSession() {
  await rpc('app_platform_session_delete', { p_server_secret: AI_SERVER_SECRET });
  cachedSession = null;
  cachedUpdatedAt = null;
}

export function getPlatformSessionStatus() {
  return {
    linked: Boolean(cachedSession),
    expiresAt: cachedSession?.expiresAt ?? null,
    updatedAt: cachedUpdatedAt,
    accountName: cachedSession?.user?.name || cachedSession?.user?.email || null,
  };
}

export function platformCloud() {
  if (!storageCloud) {
    storageCloud = createWorkBuddyCloud({
      endpoint: CLOUD_ENDPOINT,
      oauthRelayBaseUrl: CLOUD_OAUTH_RELAY,
      publishableKey: CLOUD_PUBLISHABLE_KEY,
      storage: serverSessionStorage,
      fetch: (input, init = {}) => {
        const headers = new Headers(init.headers);
        if (!headers.has('Origin')) headers.set('Origin', new URL(CLOUD_ENDPOINT).origin);
        return fetch(input, { ...init, headers });
      },
    });
  }
  return storageCloud;
}

export async function getPlatformSession() {
  if (!cachedSession) await loadStoredPlatformSession();
  try {
    const result = await platformCloud().auth.getSession();
    return result?.data?.user?.id ? result.data : null;
  } catch {
    return null;
  }
}

export async function storageReady() {
  return Boolean(await getPlatformSession());
}

export async function storageUpload(path, body, options) {
  return platformCloud().storage.upload(path, body, options);
}

export async function storageDownload(path) {
  return platformCloud().storage.download(path);
}

export async function storageRemove(paths) {
  return platformCloud().storage.remove(paths);
}

export async function storageSignedUrl(path, ttl = 600) {
  return platformCloud().storage.createSignedUrl(path, ttl);
}

export async function storageInfo(path) {
  return platformCloud().storage.info(path);
}

export async function storageSignedUpload(path) {
  return platformCloud().storage.createSignedUploadUrl(path, { upsert: false });
}

export { CLOUD_ENDPOINT, CLOUD_OAUTH_RELAY, CLOUD_PUBLISHABLE_KEY };
