import { readonly, ref } from 'vue';

export type ThemeId = 'native' | 'corporate' | 'paper' | 'swiss' | 'dark';

export interface ThemeOption {
  id: ThemeId;
  label: string;
  description: string;
  swatches: [string, string, string];
}

export const THEME_STORAGE_KEY = 'rtings.theme';

export const themeOptions: ThemeOption[] = [
  {
    id: 'native',
    label: '原生风格',
    description: '当前系统的默认视觉',
    swatches: ['#f8fafc', '#ffffff', '#2563eb']
  },
  {
    id: 'corporate',
    label: '企业简洁风',
    description: '克制商务蓝与轻描边卡片',
    swatches: ['#f8fafc', '#ffffff', '#1e40af']
  },
  {
    id: 'paper',
    label: '极简纸感',
    description: '暖纸底与低饱和蓝绿',
    swatches: ['#f7f6f3', '#ffffff', '#2383a8']
  },
  {
    id: 'swiss',
    label: '瑞士国际风格',
    description: '高对比黑白与零圆角',
    swatches: ['#ffffff', '#f4f4f4', '#0057b8']
  },
  {
    id: 'dark',
    label: '暗黑模式',
    description: '深色画布与提亮主色',
    swatches: ['#0f172a', '#1e293b', '#3b82f6']
  }
];

const VALID_THEMES = new Set<ThemeId>(themeOptions.map(theme => theme.id));

function readInitialTheme(): ThemeId {
  if (typeof window === 'undefined') return 'native';
  try {
    const stored = window.localStorage.getItem(THEME_STORAGE_KEY);
    if (stored && VALID_THEMES.has(stored as ThemeId)) return stored as ThemeId;
  } catch {
    // localStorage 不可用时使用默认主题
  }
  const attr = document.documentElement.dataset.theme;
  if (attr && VALID_THEMES.has(attr as ThemeId)) return attr as ThemeId;
  return 'native';
}

const currentTheme = ref<ThemeId>(readInitialTheme());

export function applyTheme(themeId: ThemeId): void {
  const next = VALID_THEMES.has(themeId) ? themeId : 'native';
  currentTheme.value = next;
  if (typeof document !== 'undefined') {
    document.documentElement.dataset.theme = next;
    document.documentElement.style.colorScheme = next === 'dark' ? 'dark' : 'light';
  }
  try {
    window.localStorage.setItem(THEME_STORAGE_KEY, next);
  } catch {
    // 忽略隐私模式下的存储失败
  }
  window.dispatchEvent(new CustomEvent('rtings:theme-change', { detail: next }));
}

export function initializeTheme(): void {
  applyTheme(readInitialTheme());
}

export function useTheme() {
  return {
    currentTheme: readonly(currentTheme),
    themeOptions,
    setTheme: applyTheme
  };
}
