import Chart from 'chart.js/auto';

function cssVar(name: string, fallback: string): string {
  if (typeof document === 'undefined') return fallback;
  const value = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  return value || fallback;
}

export function applyChartTheme(): void {
  Chart.defaults.font.family = '"Microsoft YaHei", "PingFang SC", system-ui, sans-serif';
  Chart.defaults.font.size = 12;
  Chart.defaults.color = cssVar('--chart-text', '#374151');
  Chart.defaults.borderColor = cssVar('--chart-grid', '#e5e7eb');
  Chart.defaults.plugins.legend.labels.usePointStyle = true;
  Chart.defaults.plugins.legend.labels.boxWidth = 8;
  Chart.defaults.plugins.legend.labels.color = cssVar('--chart-text', '#374151');
  Chart.defaults.plugins.tooltip.backgroundColor = '#111827';
  Chart.defaults.plugins.tooltip.titleColor = '#f9fafb';
  Chart.defaults.plugins.tooltip.bodyColor = '#e5e7eb';
  Chart.defaults.plugins.tooltip.borderColor = '#374151';
  Chart.defaults.plugins.tooltip.borderWidth = 1;
  Chart.defaults.elements.bar.borderRadius = 6;
  Chart.defaults.elements.point.radius = 3;
}

applyChartTheme();

export const corporatePalette = [
  '#2563eb',
  '#0f766e',
  '#7c3aed',
  '#ea580c',
  '#0284c7',
  '#16a34a',
  '#db2777',
  '#ca8a04',
  '#475569',
  '#dc2626',
  '#059669',
  '#4f46e5',
  '#0891b2',
  '#65a30d',
  '#9333ea',
  '#b45309'
];
