import { createWorkBuddyCloud } from '@tencent-ai/workbuddy-cloud-sdk';
import { CLOUD_ENDPOINT, CLOUD_OAUTH_RELAY, CLOUD_PUBLISHABLE_KEY } from './config.mjs';

const cloud = createWorkBuddyCloud({
  endpoint: CLOUD_ENDPOINT,
  oauthRelayBaseUrl: CLOUD_OAUTH_RELAY,
  publishableKey: CLOUD_PUBLISHABLE_KEY,
});

const loginAttempts = new Map();
const registerAttempts = new Map();
const LOGIN_MAX_FAILURES = 8;
const LOGIN_WINDOW_MS = 15 * 60 * 1000;
const REGISTER_MAX_ATTEMPTS = 5;
const REGISTER_WINDOW_MS = 15 * 60 * 1000;

function clientKey(request, account = '') {
  const forwardedFor = request.headers['x-forwarded-for'];
  const ip = typeof forwardedFor === 'string'
    ? forwardedFor.split(',')[0]?.trim()
    : request.socket?.remoteAddress ?? 'unknown';
  return `${ip}|${String(account).trim().toLowerCase()}`;
}

function checkWindow(map, key, maxAttempts, windowMs, message) {
  const now = Date.now();
  const current = map.get(key);
  if (!current || now > current.expiresAt) return;
  if (current.count >= maxAttempts) {
    const remainingSeconds = Math.ceil((current.expiresAt - now) / 1000);
    throw new Error(`${message}，请 ${remainingSeconds} 秒后再试`);
  }
}

function recordFailure(map, key, windowMs) {
  const now = Date.now();
  const current = map.get(key);
  if (!current || now > current.expiresAt) {
    map.set(key, { count: 1, expiresAt: now + windowMs });
    return;
  }
  current.count += 1;
  current.expiresAt = Math.max(current.expiresAt, now + windowMs);
}

function clearAttempts(map, key) {
  map.delete(key);
}

async function rpc(name, params) {
  const result = await cloud.database.rpc(name, params);
  if (result.error) {
    const raw = result.error;
    const message = raw?.message || raw?.error?.message || raw?.message || '云服务请求失败';
    throw new Error(message);
  }
  return result.data;
}

export async function registerAppUser(request, input) {
  const key = clientKey(request, input.account);
  checkWindow(registerAttempts, key, REGISTER_MAX_ATTEMPTS, REGISTER_WINDOW_MS, '注册尝试过于频繁');
  const result = await rpc('app_register', {
    p_account: input.account,
    p_employee_no: input.employeeNo,
    p_name: input.name,
    p_password: input.password,
  });
  clearAttempts(registerAttempts, key);
  return result;
}

export async function loginAppUser(request, input) {
  const key = clientKey(request, input.account);
  try {
    checkWindow(loginAttempts, key, LOGIN_MAX_FAILURES, LOGIN_WINDOW_MS, '登录尝试过于频繁');
    const result = await rpc('app_login', {
      p_account: input.account,
      p_password: input.password,
    });
    clearAttempts(loginAttempts, key);
    return result;
  } catch (error) {
    recordFailure(loginAttempts, key, LOGIN_WINDOW_MS);
    throw error;
  }
}

export async function logoutAppUser(token) {
  return rpc('app_logout', { p_token: token });
}

export async function fetchPublicSystemStatus() {
  return rpc('app_get_public_system_status', {});
}

export async function fetchAppUser(token) {
  return rpc('app_current_user', { p_token: token });
}
