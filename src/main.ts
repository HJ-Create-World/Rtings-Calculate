import { createApp } from 'vue';
import App from './App.vue';
import { router } from './router';
import { initializeTheme } from './composables/useTheme';
import { applyChartTheme } from './utils/chartTheme';
import { completePlatformLinkCallback } from './services/platformSession';
import './styles.css';
import './styles/themes.css';
import './styles/theme-overrides.css';

async function bootstrap() {
  try {
    const linked = await completePlatformLinkCallback();
    if (linked && !window.location.hash) window.location.hash = '#/admin';
  } catch {
    // 同步授权失败不阻断主应用加载
  }

  initializeTheme();
  applyChartTheme();
  createApp(App).use(router).mount('#app');
}

void bootstrap();
