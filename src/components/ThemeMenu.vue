<script setup lang="ts">
import { onBeforeUnmount, onMounted, ref } from 'vue';
import { useTheme } from '../composables/useTheme';

const { currentTheme, themeOptions, setTheme } = useTheme();
const open = ref(false);
const rootRef = ref<HTMLElement | null>(null);

function toggle() {
  open.value = !open.value;
}

function choose(themeId: (typeof themeOptions)[number]['id']) {
  setTheme(themeId);
  open.value = false;
}

function handlePointerDown(event: MouseEvent) {
  if (!open.value) return;
  const target = event.target as Node;
  if (rootRef.value?.contains(target)) return;
  open.value = false;
}

function handleKeydown(event: KeyboardEvent) {
  if (event.key === 'Escape') open.value = false;
}

onMounted(() => {
  document.addEventListener('mousedown', handlePointerDown, true);
  document.addEventListener('keydown', handleKeydown);
});

onBeforeUnmount(() => {
  document.removeEventListener('mousedown', handlePointerDown, true);
  document.removeEventListener('keydown', handleKeydown);
});
</script>

<template>
  <div ref="rootRef" class="relative">
    <button
      type="button"
      class="inline-flex h-11 items-center gap-0 rounded-2xl border border-gray-200 bg-white px-2 shadow-sm transition-all duration-200 ease-out hover:-translate-y-0.5 hover:bg-gray-50 hover:shadow-md focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 sm:h-[66px] sm:gap-3 sm:px-4"
      :aria-expanded="open"
      aria-haspopup="menu"
      aria-label="切换界面主题"
      title="切换界面主题"
      @click="toggle"
    >
      <span class="flex h-8 w-8 shrink-0 items-center justify-center rounded-full bg-blue-50 text-blue-700 sm:h-10 sm:w-10">
        <svg class="h-4 w-4 sm:h-5 sm:w-5" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="M12 3a9 9 0 1 0 9 9c0-1.1-.9-2-2-2h-1.2a1.8 1.8 0 0 1-1.3-3.1A2.5 2.5 0 0 0 12 3Z" />
          <circle cx="7.5" cy="10.5" r="1" fill="currentColor" stroke="none" />
          <circle cx="10.5" cy="7.5" r="1" fill="currentColor" stroke="none" />
          <circle cx="14.5" cy="7.9" r="1" fill="currentColor" stroke="none" />
        </svg>
      </span>
      <span class="hidden min-w-0 text-left sm:block">
        <span class="block text-sm font-semibold text-gray-900">界面主题</span>
        <span class="mt-0.5 block text-xs text-gray-500">{{ themeOptions.find(item => item.id === currentTheme)?.label ?? '原生风格' }}</span>
      </span>
    </button>

    <div
      v-if="open"
      class="absolute right-0 top-full z-50 mt-2 w-64 rounded-xl border border-gray-200 bg-white p-2 shadow-lg"
      role="menu"
      aria-label="界面主题"
    >
      <p class="px-2 pb-2 pt-1 text-xs font-medium text-gray-500">界面主题</p>
      <button
        v-for="theme in themeOptions"
        :key="theme.id"
        type="button"
        role="menuitemradio"
        :aria-checked="currentTheme === theme.id"
        class="flex w-full items-center gap-3 rounded-lg px-2 py-2 text-left transition-colors duration-150 ease-out"
        :class="currentTheme === theme.id ? 'bg-blue-50 text-blue-700' : 'text-gray-700 hover:bg-gray-50'"
        @click="choose(theme.id)"
      >
        <span class="flex shrink-0 -space-x-1" aria-hidden="true">
          <span
            v-for="(color, index) in theme.swatches"
            :key="index"
            class="h-5 w-5 rounded-full border border-white shadow-sm"
            :style="{ backgroundColor: color }"
          ></span>
        </span>
        <span class="min-w-0 flex-1">
          <span class="block truncate text-sm font-medium">{{ theme.label }}</span>
          <span class="mt-0.5 block truncate text-[11px] text-gray-500">{{ theme.description }}</span>
        </span>
        <svg v-if="currentTheme === theme.id" class="h-4 w-4 shrink-0 text-blue-600" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path d="m20 6-11 11-5-5" />
        </svg>
      </button>
    </div>
  </div>
</template>
