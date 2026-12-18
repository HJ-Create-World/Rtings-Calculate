import { createWorkBuddyCloud } from '@tencent-ai/workbuddy-cloud-sdk';
import { useAuth } from '../composables/useAuth';

interface LinkConfig {
  endpoint: string;
  oauthRelayBaseUrl: string;
  publishableKey: string;
}

export interface PlatformSessionStatus {
  linked: boolean;
  expiresAt: number | null;
  updatedAt: string | null;
  accountName?: string | null;
  storageReady?: boolean;
}

const LINK_ERROR_KEY = 'rtings.platform-link-error';

function appToken(): string {
  const token = useAuth().session.value?.token;
  if (!token) throw new Error('请先以管理员账号登录');
  return token;
}

async function apiRequest<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(path, {
    ...init,
    headers: {
      'Content-Type': 'application/json',
      'X-App-Token': appToken(),
      Authorization: `Bearer ${appToken()}`,
      ...(init?.headers ?? {})
    }
  });
  const payload = await response.json().catch(() => null);
  if (!response.ok) {
    throw new Error((payload as { error?: string })?.error || `请求失败（HTTP ${response.status}）`);
  }
  return payload as T;
}

function createLinkClient(config: LinkConfig) {
  return createWorkBuddyCloud({
    endpoint: config.endpoint,
    oauthRelayBaseUrl: config.oauthRelayBaseUrl,
    publishableKey: config.publishableKey,
    storage: window.sessionStorage
  });
}

export function getPlatformSessionStatus() {
  return apiRequest<PlatformSessionStatus>('/api/platform-session/status');
}

export function disconnectPlatformSession() {
  return apiRequest<{ linked: boolean }>('/api/platform-session', { method: 'DELETE' });
}

export async function startPlatformLink() {
  const config = await apiRequest<LinkConfig>('/api/platform-session/config');
  const cloud = createLinkClient(config);
  const back = new URL(window.location.href);
  for (const key of ['code', 'state', 'provider']) back.searchParams.delete(key);
  back.hash = '';
  const result = await cloud.auth.signInWithOAuth({
    provider: 'workbuddy',
    redirectTo: back.toString()
  });
  if (result.error) throw new Error(result.error.message || '无法发起云存储授权');
  window.location.assign(result.data.url);
}

export async function completePlatformLinkCallback(): Promise<boolean> {
  const url = new URL(window.location.href);
  if (!url.searchParams.has('code') && !url.searchParams.has('state')) return false;

  try {
    const config = await apiRequest<LinkConfig>('/api/platform-session/config');
    const cloud = createLinkClient(config);
    const result = await cloud.auth.handleWorkBuddyCallback();
    for (const key of ['code', 'state', 'provider']) url.searchParams.delete(key);
    window.history.replaceState(null, '', url.toString());
    if (result.error) throw new Error(result.error.message || '云存储授权失败');
    if (!result.data) return false;

    const current = await cloud.auth.getSession();
    if (!current.data) throw new Error('授权成功但没有取得可用会话');
    await apiRequest<PlatformSessionStatus>('/api/platform-session', {
      method: 'POST',
      body: JSON.stringify({ session: current.data })
    });
    window.sessionStorage.removeItem(`workbuddy-cloud.session.${config.publishableKey}`);
    window.sessionStorage.removeItem(LINK_ERROR_KEY);
    return true;
  } catch (error) {
    try {
      window.sessionStorage.setItem(
        LINK_ERROR_KEY,
        error instanceof Error ? error.message : '云存储授权失败'
      );
    } catch {
      // ignore
    }
    return false;
  }
}

export function readPlatformLinkError(): string {
  try {
    const value = window.sessionStorage.getItem(LINK_ERROR_KEY);
    if (value) window.sessionStorage.removeItem(LINK_ERROR_KEY);
    return value ?? '';
  } catch {
    return '';
  }
}
