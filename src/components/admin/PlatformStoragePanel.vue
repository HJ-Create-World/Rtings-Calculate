<script setup lang="ts">
import { onMounted, ref } from 'vue';
import {
  disconnectPlatformSession,
  getPlatformSessionStatus,
  readPlatformLinkError,
  startPlatformLink,
  type PlatformSessionStatus
} from '../../services/platformSession';
import { mutedTextClass, primaryButtonClass, secondaryButtonClass } from '../../utils/ui';

const status = ref<PlatformSessionStatus | null>(null);
const loading = ref(false);
const linking = ref(false);
const error = ref('');
const notice = ref('');

async function load() {
  loading.value = true;
  error.value = '';
  try {
    status.value = await getPlatformSessionStatus();
  } catch (err) {
    error.value = err instanceof Error ? err.message : '云存储授权状态读取失败';
  } finally {
    loading.value = false;
  }
}

async function connect() {
  linking.value = true;
  error.value = '';
  try {
    await startPlatformLink();
  } catch (err) {
    error.value = err instanceof Error ? err.message : '发起云存储授权失败';
    linking.value = false;
  }
}

async function disconnect() {
  if (!window.confirm('断开后所有用户都无法上传或查看测试方法附件，确定断开云存储授权？')) return;
  loading.value = true;
  error.value = '';
  notice.value = '';
  try {
    await disconnectPlatformSession();
    status.value = { linked: false, expiresAt: null, updatedAt: null, storageReady: false };
    notice.value = '云存储授权已断开';
  } catch (err) {
    error.value = err instanceof Error ? err.message : '断开云存储授权失败';
  } finally {
    loading.value = false;
  }
}

onMounted(async () => {
  const linkError = readPlatformLinkError();
  if (linkError) error.value = linkError;
  await load();
});
</script>

<template>
  <section class="rounded-xl border border-gray-200 bg-white p-6 shadow-sm">
    <div class="flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
      <div>
        <h2 class="text-xl font-semibold tracking-tight text-gray-900">测试方法云存储授权</h2>
        <p :class="['mt-2 text-sm leading-6', mutedTextClass]">
          管理员连接一次平台存储账号后，所有具备测试方法权限的工程师都可以使用自己的系统账号上传图片、文档和视频，不需要单独登录平台账号。
        </p>
      </div>
      <button :class="secondaryButtonClass" :disabled="loading" @click="load">
        {{ loading ? '检测中…' : '重新检测' }}
      </button>
    </div>

    <p v-if="notice" class="mt-4 rounded-lg bg-green-50 p-3 text-sm text-green-700">{{ notice }}</p>
    <p v-if="error" class="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">{{ error }}</p>

    <div class="mt-5 grid gap-4 md:grid-cols-3">
      <article class="rounded-xl bg-gray-50 p-4">
        <p class="text-xs text-gray-500">授权状态</p>
        <strong class="mt-1 block text-lg" :class="status?.linked ? 'text-emerald-700' : 'text-amber-700'">
          {{ status ? (status.linked ? '已连接' : '未连接') : '检测中…' }}
        </strong>
      </article>
      <article class="rounded-xl bg-gray-50 p-4">
        <p class="text-xs text-gray-500">云存储可用</p>
        <strong class="mt-1 block text-lg" :class="status?.storageReady ? 'text-emerald-700' : 'text-amber-700'">
          {{ status?.storageReady ? '可用' : '不可用' }}
        </strong>
      </article>
      <article class="rounded-xl bg-gray-50 p-4">
        <p class="text-xs text-gray-500">授权账号</p>
        <strong class="mt-1 block truncate text-lg text-gray-900">{{ status?.accountName || '—' }}</strong>
      </article>
    </div>

    <div class="mt-5 flex flex-wrap items-center gap-3">
      <button v-if="!status?.linked" :class="primaryButtonClass" :disabled="linking" @click="connect">
        {{ linking ? '正在跳转…' : '连接云存储账号' }}
      </button>
      <button v-else :class="secondaryButtonClass" :disabled="loading" @click="disconnect">
        断开授权
      </button>
      <span v-if="status?.expiresAt" :class="['text-xs', mutedTextClass]">
        当前访问凭证有效期至 {{ new Date(status.expiresAt).toLocaleString('zh-CN') }}（系统自动续期）
      </span>
    </div>

    <p v-if="status?.linked && !status?.storageReady" class="mt-4 rounded-lg bg-amber-50 p-3 text-sm text-amber-700">
      平台账号已连接，但云存储会话暂不可用。请点击「重新检测」，仍失败时断开后重新连接。
    </p>
  </section>
</template>
