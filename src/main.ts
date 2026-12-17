import { createApp } from 'vue';
import App from './App.vue';
import { router } from './router';
import { initializeTheme } from './composables/useTheme';
import { applyChartTheme } from './utils/chartTheme';
import './styles.css';
import './styles/themes.css';
import './styles/theme-overrides.css';

initializeTheme();
applyChartTheme();

createApp(App).use(router).mount('#app');
