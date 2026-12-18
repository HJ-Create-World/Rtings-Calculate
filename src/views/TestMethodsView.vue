<script setup lang="ts">
import { computed, ref, watch } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import type { ChartConfiguration } from 'chart.js';
import BaseChart from '../components/charts/BaseChart.vue';
import UiSelect from '../components/UiSelect.vue';
import { rtingsBaselinesV3 } from '../data/rtingsRule';
import { useAuth } from '../composables/useAuth';
import { useRuleRuntime } from '../composables/useRuleRuntime';
import {
  deleteTestMethodMedia,
  fetchTestMethodDoc,
  getTestMethodMediaUrl,
  listTestMethodMedia,
  replaceTestMethodMedia,
  saveTestMethodDoc,
  testMethodErrorMessage,
  uploadTestMethodMedia,
  type TestMethodDoc,
  type TestMethodMedia,
  type TestMethodMediaKind
} from '../services/testMethods';
import type { ObjectiveMapping, ScoreNode } from '../core/types';
import { cardClass, inputClass, mutedTextClass, primaryButtonClass, secondaryButtonClass, sectionTitleClass } from '../utils/ui';

const route = useRoute();
const router = useRouter();
const { currentRule } = useRuleRuntime();
const { session, currentUser, isAdmin } = useAuth();

const props = defineProps<{ rangeMax?: number }>();

const leafNodes = computed(() => currentRule.value.nodes.filter(
  node => node.kind === 'leaf' && node.includeInParent
));

const nodeById = computed(() => new Map<string, ScoreNode>(
  currentRule.value.nodes.map(node => [node.id, node])
));
const mappingById = computed(() => new Map<string, ObjectiveMapping>(
  currentRule.value.mappings.map(item => [item.id, item])
));

const selectedNodeId = ref(
  typeof route.query.nodeId === 'string' && nodeById.value.has(route.query.nodeId)
    ? route.query.nodeId
    : leafNodes.value[0]?.id ?? ''
);

const node = computed(() => nodeById.value.get(selectedNodeId.value) ?? null);
const parent = computed(() =>
  node.value?.parentId ? nodeById.value.get(node.value.parentId) ?? null : null
);
const grandParent = computed(() =>
  parent.value?.parentId ? nodeById.value.get(parent.value.parentId) ?? null : null
);
const mapping = computed(() =>
  node.value?.mappingId ? mappingById.value.get(node.value.mappingId) ?? null : null
);

watch(
  () => route.query.nodeId,
  value => {
    if (typeof value === 'string' && nodeById.value.has(value)) {
      selectedNodeId.value = value;
    }
  }
);

const nodeOptions = computed(() =>
  leafNodes.value.map(item => {
    const parentNode = item.parentId ? nodeById.value.get(item.parentId) : null;
    return {
      value: item.id,
      label: parentNode ? `${parentNode.label} / ${item.label}` : item.label
    };
  })
);

interface OfficialSample {
  product: string;
  raw: number | null;
  rawText: string;
  score: number | null;
}

const officialSamples = computed<OfficialSample[]>(() =>
  rtingsBaselinesV3.items
    .map(product => ({
      product: product.label,
      raw: product.inputs[selectedNodeId.value]?.objective?.value ?? null,
      rawText: product.inputs[selectedNodeId.value]?.objective?.text ?? '',
      score: product.expectedScores[selectedNodeId.value] ?? null
    }))
    .sort((left, right) => (right.score ?? -1) - (left.score ?? -1))
);

const scoredSamples = computed(() =>
  officialSamples.value.filter(sample => sample.score !== null)
);

const scatterData = computed(() =>
  scoredSamples.value
    .filter(sample => sample.raw !== null)
    .map(sample => ({ x: sample.raw!, y: sample.score! }))
);

const normalizedAnchors = computed(() =>
  (mapping.value?.anchors ?? []).map(item =>
    Array.isArray(item)
      ? { value: item[0], score: item[1] }
      : item
  )
);

const curveDataset = computed(() => {
  if (mapping.value?.kind === 'anchors') {
    return normalizedAnchors.value.map(anchor => ({ x: anchor.value, y: anchor.score }));
  }
  if (mapping.value?.kind === 'intervals') {
    return (mapping.value.intervals ?? []).map(interval => ({
      x: interval.min === null
        ? props.rangeMax ?? 10
        : (interval.min + (interval.max ?? interval.min + 1)) / 2,
      y: interval.scoreTenths / 10
    }));
  }
  return scatterData.value;
});

const curveConfiguration = computed<ChartConfiguration<'scatter'>>(() => ({
  type: 'scatter',
  data: {
    datasets: [
      {
        label: '评分规则曲线',
        data: curveDataset.value,
        showLine: true,
        borderColor: '#2563eb',
        backgroundColor: 'rgba(37,99,235,0.14)',
        pointRadius: 3,
        borderWidth: 2,
        tension: 0.2
      },
      {
        label: '官方实测样本',
        data: scatterData.value,
        borderColor: 'transparent',
        backgroundColor: '#f59e0b',
        pointRadius: 4
      }
    ]
  },
  options: {
    responsive: true,
    maintainAspectRatio: false,
    plugins: { legend: { position: 'bottom' } },
    scales: {
      x: {
        type: 'linear',
        title: { display: true, text: mapping.value?.unit || '实测值' },
        grid: { color: '#f3f4f6' }
      },
      y: {
        min: 0,
        max: 10,
        title: { display: true, text: '得分' },
        grid: { color: '#f3f4f6' },
        ticks: { stepSize: 2 }
      }
    }
  }
}));

const distributionConfiguration = computed<ChartConfiguration<'bar'>>(() => {
  const values = officialSamples.value
    .map(sample => sample.raw)
    .filter((value): value is number => value !== null && Number.isFinite(value));

  if (!values.length) {
    return {
      type: 'bar',
      data: { labels: ['暂无实测数据'], datasets: [{ label: '样本数', data: [0], backgroundColor: '#94a3b8' }] },
      options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } } }
    };
  }

  const min = Math.min(...values);
  const max = Math.max(...values);
  const bucketCount = 10;
  const width = max === min ? 1 : (max - min) / bucketCount;
  const labels: string[] = [];
  const counts = Array.from({ length: bucketCount }, () => 0);

  values.forEach(value => {
    const index = max === min
      ? 0
      : Math.min(bucketCount - 1, Math.floor((value - min) / width));
    counts[index] += 1;
  });

  for (let index = 0; index < bucketCount; index += 1) {
    const start = min + index * width;
    const end = min + (index + 1) * width;
    labels.push(`${start.toFixed(max - min > 20 ? 0 : 1)}~${end.toFixed(max - min > 20 ? 0 : 1)}`);
  }

  return {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: '官方样本数',
        data: counts,
        backgroundColor: 'rgba(37,99,235,0.72)',
        borderRadius: 6
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        x: { grid: { display: false } },
        y: { beginAtZero: true, grid: { color: '#f3f4f6' }, ticks: { precision: 0 } }
      }
    }
  };
});

const methodFields = [
  { key: 'summary', title: '测试目的与评分口径', placeholder: '说明测试目的、使用场景以及得分判定口径' },
  { key: 'equipment', title: '测试设备', placeholder: '设备型号、校准状态、连接方式与关键参数' },
  { key: 'environment', title: '测试环境', placeholder: '环境光照、温湿度、屏幕设置与测试距离' },
  { key: 'steps', title: '测试步骤', placeholder: '测试准备、执行动作、判定口径与复测规则' },
  { key: 'dataProcessing', title: '数据处理', placeholder: '采样方式、平均值/中位数、剔除规则与单位换算' },
  { key: 'notes', title: '备注与风险', placeholder: '边界情况、方法差异、机型注意事项' }
] as const;

function emptyMethodDoc(nodeId = ''): TestMethodDoc {
  return {
    nodeId,
    summary: '',
    equipment: '',
    environment: '',
    steps: '',
    dataProcessing: '',
    notes: '',
    updatedAt: null
  };
}

const methodDoc = ref<TestMethodDoc>(emptyMethodDoc());
const methodForm = ref<TestMethodDoc>(emptyMethodDoc());
const methodLoading = ref(false);
const methodSaving = ref(false);
const methodEditing = ref(false);
const methodError = ref('');
const methodNotice = ref('');
const mediaList = ref<TestMethodMedia[]>([]);
const mediaLoading = ref(false);
const mediaUploading = ref(false);
const mediaError = ref('');
const mediaNotice = ref('');
const uploadKind = ref<TestMethodMediaKind>('image');
const previewMedia = ref<{ media: TestMethodMedia; url: string } | null>(null);
const previewLoadingId = ref('');
const mediaReplacingId = ref('');
const mediaKindOptions = [
  { value: 'image', label: '图片' },
  { value: 'video', label: '视频' },
  { value: 'document', label: '文档' }
];
const mediaAccept: Record<TestMethodMediaKind, string> = {
  image: 'image/png,image/jpeg,image/webp,image/gif',
  video: 'video/mp4,video/webm,video/quicktime,video/x-matroska,video/ogg',
  document: '.pdf,.doc,.docx,.xls,.xlsx,.ppt,.pptx,.txt,.csv,.zip'
};

const hasMethodContent = computed(() =>
  methodFields.some(field => Boolean(methodDoc.value[field.key].trim()))
);

async function loadMethodDoc(nodeId: string) {
  const token = session.value?.token;
  methodError.value = '';
  methodNotice.value = '';
  methodEditing.value = false;
  methodDoc.value = emptyMethodDoc(nodeId);
  methodForm.value = emptyMethodDoc(nodeId);
  if (!token || !nodeId) return;
  methodLoading.value = true;
  try {
    const doc = await fetchTestMethodDoc(token, nodeId);
    methodDoc.value = doc;
    methodForm.value = { ...doc };
  } catch (error) {
    methodError.value = testMethodErrorMessage(error);
  } finally {
    methodLoading.value = false;
  }
}

function startMethodEdit() {
  methodForm.value = { ...methodDoc.value };
  methodError.value = '';
  methodNotice.value = '';
  methodEditing.value = true;
}

function cancelMethodEdit() {
  methodForm.value = { ...methodDoc.value };
  methodEditing.value = false;
  methodError.value = '';
}

async function saveMethodDoc() {
  const token = session.value?.token;
  if (!token || !selectedNodeId.value) return;
  methodSaving.value = true;
  methodError.value = '';
  methodNotice.value = '';
  try {
    const saved = await saveTestMethodDoc(token, selectedNodeId.value, {
      summary: methodForm.value.summary,
      equipment: methodForm.value.equipment,
      environment: methodForm.value.environment,
      steps: methodForm.value.steps,
      dataProcessing: methodForm.value.dataProcessing,
      notes: methodForm.value.notes
    });
    methodDoc.value = saved;
    methodForm.value = { ...saved };
    methodEditing.value = false;
    methodNotice.value = '测试方法已保存到云端';
  } catch (error) {
    methodError.value = testMethodErrorMessage(error, '保存测试方法失败');
  } finally {
    methodSaving.value = false;
  }
}

async function loadMethodMedia(nodeId: string) {
  const token = session.value?.token;
  mediaError.value = '';
  mediaNotice.value = '';
  mediaList.value = [];
  previewMedia.value = null;
  if (!token || !nodeId) return;
  mediaLoading.value = true;
  try {
    mediaList.value = await listTestMethodMedia(token, nodeId);
  } catch (error) {
    mediaError.value = testMethodErrorMessage(error, '附件资料加载失败');
  } finally {
    mediaLoading.value = false;
  }
}

function formatBytes(bytes: number): string {
  if (!Number.isFinite(bytes) || bytes <= 0) return '0 B';
  if (bytes < 1024) return `${bytes} B`;
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
  if (bytes < 1024 * 1024 * 1024) return `${(bytes / 1024 / 1024).toFixed(1)} MB`;
  return `${(bytes / 1024 / 1024 / 1024).toFixed(2)} GB`;
}

function mediaKindLabel(kind: TestMethodMediaKind): string {
  return kind === 'image' ? '图片' : kind === 'video' ? '视频' : '文档';
}

async function handleMediaFile(event: Event) {
  const input = event.target as HTMLInputElement;
  const file = input.files?.[0];
  input.value = '';
  const token = session.value?.token;
  if (!file || !token || !selectedNodeId.value) return;
  mediaUploading.value = true;
  mediaError.value = '';
  mediaNotice.value = '';
  try {
    const media = await uploadTestMethodMedia(token, {
      nodeId: selectedNodeId.value,
      kind: uploadKind.value,
      file
    });
    mediaList.value = [media, ...mediaList.value];
    mediaNotice.value = `已上传：${media.fileName}`;
  } catch (error) {
    mediaError.value = testMethodErrorMessage(error, '上传附件失败');
  } finally {
    mediaUploading.value = false;
  }
}

async function openMedia(media: TestMethodMedia) {
  const token = session.value?.token;
  if (!token) return;
  previewLoadingId.value = media.id;
  mediaError.value = '';
  try {
    const result = await getTestMethodMediaUrl(token, media.id);
    if (media.kind === 'image' || media.kind === 'video') {
      previewMedia.value = { media, url: result.url };
    } else {
      window.open(result.url, '_blank', 'noopener,noreferrer');
    }
  } catch (error) {
    mediaError.value = testMethodErrorMessage(error, '打开附件失败');
  } finally {
    previewLoadingId.value = '';
  }
}

async function downloadMedia(media: TestMethodMedia) {
  const token = session.value?.token;
  if (!token) return;
  previewLoadingId.value = `download-${media.id}`;
  mediaError.value = '';
  try {
    const result = await getTestMethodMediaUrl(token, media.id);
    const downloadUrl = `${result.url}${result.url.includes('?') ? '&' : '?'}download=${encodeURIComponent(media.fileName)}`;
    const link = document.createElement('a');
    link.href = downloadUrl;
    link.download = media.fileName;
    link.target = '_blank';
    link.rel = 'noopener noreferrer';
    document.body.appendChild(link);
    link.click();
    link.remove();
  } catch (error) {
    mediaError.value = testMethodErrorMessage(error, '下载附件失败');
  } finally {
    previewLoadingId.value = '';
  }
}

async function handleReplaceMedia(media: TestMethodMedia, event: Event) {
  const input = event.target as HTMLInputElement;
  const file = input.files?.[0];
  input.value = '';
  const token = session.value?.token;
  if (!file || !token) return;
  if (!window.confirm(`确定用「${file.name}」替换「${media.fileName}」？原文件将从云端删除。`)) return;
  mediaReplacingId.value = media.id;
  mediaError.value = '';
  mediaNotice.value = '';
  try {
    const updated = await replaceTestMethodMedia(token, media, file);
    mediaList.value = mediaList.value.map(item => (item.id === updated.id ? { ...item, ...updated } : item));
    if (previewMedia.value?.media.id === media.id) previewMedia.value = null;
    mediaNotice.value = `已替换：${updated.fileName}`;
  } catch (error) {
    mediaError.value = testMethodErrorMessage(error, '替换附件失败');
  } finally {
    mediaReplacingId.value = '';
  }
}

async function removeMedia(media: TestMethodMedia) {
  const token = session.value?.token;
  if (!token) return;
  if (!window.confirm(`确定删除附件「${media.fileName}」？删除后无法恢复。`)) return;
  mediaError.value = '';
  mediaNotice.value = '';
  try {
    await deleteTestMethodMedia(token, media.id);
    mediaList.value = mediaList.value.filter(item => item.id !== media.id);
    if (previewMedia.value?.media.id === media.id) previewMedia.value = null;
    mediaNotice.value = '附件已删除';
  } catch (error) {
    mediaError.value = testMethodErrorMessage(error, '删除附件失败');
  }
}

watch(selectedNodeId, nodeId => {
  void loadMethodDoc(nodeId);
  void loadMethodMedia(nodeId);
}, { immediate: true });

const mappingTypeLabel = computed(() => {
  const kind = mapping.value?.kind;
  if (kind === 'anchors') return '锚点插值';
  if (kind === 'intervals') return '区间映射';
  if (kind === 'categorical') return '类别映射';
  if (kind === 'identity') return '主观直评';
  return '未配置';
});

function goToTestMethod(nodeId: string) {
  void router.push({ path: '/methods', query: { nodeId } });
}

defineExpose({ goToTestMethod });
</script>

<template>
  <section :class="cardClass" class="mb-6 p-6">
    <div class="flex flex-col gap-3 lg:flex-row lg:items-end lg:justify-between">
      <div>
        <h1 :class="['text-2xl md:text-3xl', sectionTitleClass]">测试方法与评分规则</h1>
        <p :class="['mt-2 text-sm', mutedTextClass]">
          展示测试项的推断依据：评分曲线、官方数据分布、实测样本与规则映射
        </p>
      </div>
      <UiSelect
        v-model="selectedNodeId"
        :options="nodeOptions"
        aria-label="选择测试项"
        searchable
      />
    </div>
  </section>

  <section v-if="node" :class="cardClass" class="mb-6 p-6">
    <div class="grid gap-6 lg:grid-cols-3">
      <article class="lg:col-span-2">
        <h2 class="text-xl font-semibold tracking-tight text-gray-900">{{ node.label }}</h2>
        <p :class="['mt-2 text-sm', mutedTextClass]">
          {{ grandParent?.label ?? '' }} / {{ parent?.label ?? '' }} · {{ mappingTypeLabel }}
        </p>
        <div class="mt-5 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          <div class="rounded-lg bg-gray-50 p-4">
            <p class="text-xs text-gray-500">相对父项权重</p>
            <strong class="mt-1 block text-lg text-blue-700">
              {{ node.weight === null ? '不计入' : `${(node.weight * 100).toFixed(1)}%` }}
            </strong>
          </div>
          <div class="rounded-lg bg-gray-50 p-4">
            <p class="text-xs text-gray-500">评分方向</p>
            <strong class="mt-1 block text-lg text-gray-900">
              {{ mapping?.direction === 'lowerBetter' ? '越小越好' : '越大越好' }}
            </strong>
          </div>
          <div class="rounded-lg bg-gray-50 p-4">
            <p class="text-xs text-gray-500">证据来源</p>
            <strong class="mt-1 block text-lg text-gray-900">
              {{ mapping?.source ?? '工程师评分' }}
            </strong>
          </div>
          <div class="rounded-lg bg-gray-50 p-4">
            <p class="text-xs text-gray-500">证据等级</p>
            <strong class="mt-1 block text-lg text-gray-900">{{ mapping?.evidence ?? '—' }}</strong>
          </div>
        </div>
      </article>

      <article class="rounded-xl bg-blue-50 p-5">
        <h3 class="text-base font-semibold text-blue-700">测试方法</h3>
        <p class="mt-2 text-sm leading-6 text-blue-700">
          记录测试目的、设备、环境、步骤、数据处理与风险备注。
          保存后按测试项沉淀到云端，所有人查看当前测试项时都会看到统一版本。
        </p>
        <p class="mt-3 text-xs text-blue-700">
          当前状态：{{ hasMethodContent ? '已录入' : '待录入' }}
        </p>
      </article>
    </div>
  </section>

  <section :class="cardClass" class="mb-6 p-6">
    <h2 class="text-xl font-semibold tracking-tight text-gray-900">评分预测曲线</h2>
    <p :class="['mt-2 text-sm', mutedTextClass]">
      蓝线是当前规则映射出的分数曲线；黄色点为 107 款官方机型的实测值与官方得分。
    </p>
    <BaseChart
      class="mt-4"
      :configuration="curveConfiguration"
      height="420px"
      :chart-title="`${node?.label ?? '测试项'} 评分预测曲线`"
      label="测试项评分预测曲线"
    />
  </section>

  <section :class="cardClass" class="mb-6 p-6">
    <h2 class="text-xl font-semibold tracking-tight text-gray-900">测试数据分布</h2>
    <p :class="['mt-2 text-sm', mutedTextClass]">基于 Rtings 官方基线数据的实测值分布。</p>
    <BaseChart
      class="mt-4"
      :configuration="distributionConfiguration"
      height="320px"
      :chart-title="`${node?.label ?? '测试项'} 测试数据分布`"
      label="测试项数据分布"
    />
  </section>

  <section :class="cardClass" class="mb-6 p-6">
    <div class="flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
      <div>
        <h2 class="text-xl font-semibold tracking-tight text-gray-900">测试方法资料</h2>
        <p :class="['mt-2 text-sm', mutedTextClass]">
          按测试项沉淀设备、环境、步骤与注意事项；保存后写入云端统一知识库。
        </p>
      </div>
      <div class="flex flex-wrap gap-2">
        <button v-if="!methodEditing" :class="primaryButtonClass" :disabled="methodLoading" @click="startMethodEdit">
          {{ hasMethodContent ? '编辑测试方法' : '录入测试方法' }}
        </button>
        <template v-else>
          <button :class="secondaryButtonClass" :disabled="methodSaving" @click="cancelMethodEdit">取消</button>
          <button :class="primaryButtonClass" :disabled="methodSaving" @click="saveMethodDoc">
            {{ methodSaving ? '保存中…' : '保存到云端' }}
          </button>
        </template>
      </div>
    </div>

    <p v-if="methodNotice" class="mt-4 rounded-lg bg-green-50 p-3 text-sm text-green-700">{{ methodNotice }}</p>
    <p v-if="methodError" class="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">{{ methodError }}</p>
    <p v-if="methodLoading" :class="['mt-4 text-sm', mutedTextClass]">正在读取测试方法…</p>

    <div v-if="methodEditing" class="mt-4 grid gap-4">
      <label v-for="field in methodFields" :key="field.key" class="grid gap-2">
        <span class="text-sm font-medium text-gray-700">{{ field.title }}</span>
        <textarea
          v-model="methodForm[field.key]"
          rows="4"
          :class="inputClass"
          :placeholder="field.placeholder"
        />
      </label>
    </div>

    <div v-else class="mt-4 grid gap-4 md:grid-cols-2">
      <article
        v-for="field in methodFields"
        :key="field.key"
        class="rounded-xl border border-gray-200 bg-gray-50 p-4"
        :class="field.key === 'steps' ? 'md:col-span-2' : ''"
      >
        <h3 class="text-sm font-semibold text-gray-900">{{ field.title }}</h3>
        <p
          v-if="methodDoc[field.key].trim()"
          class="mt-2 whitespace-pre-wrap text-sm leading-6 text-gray-700"
        >
          {{ methodDoc[field.key] }}
        </p>
        <p v-else :class="['mt-2 text-sm', mutedTextClass]">尚未录入</p>
      </article>
    </div>

    <p v-if="methodDoc.updatedAt" :class="['mt-4 text-xs', mutedTextClass]">
      最近更新：{{ new Date(methodDoc.updatedAt).toLocaleString('zh-CN') }}
    </p>
  </section>

  <section :class="cardClass" class="mb-6 p-6">
    <div class="flex flex-col gap-3 md:flex-row md:items-start md:justify-between">
      <div>
        <h2 class="text-xl font-semibold tracking-tight text-gray-900">相关资料附件</h2>
        <p :class="['mt-2 text-sm', mutedTextClass]">
          支持图片、文档与视频资料；由管理员统一授权云存储后，工程师使用本系统账号直接上传与查看。
        </p>
      </div>
      <div class="flex items-center gap-2 text-xs text-gray-500">
        <span>{{ mediaList.length }} 个附件</span>
      </div>
    </div>

    <div class="mt-4 grid gap-3 rounded-xl border border-dashed border-gray-300 bg-gray-50 p-4 md:grid-cols-[180px_1fr]">
      <UiSelect v-model="uploadKind" :options="mediaKindOptions" aria-label="选择附件类型" />
      <label class="flex min-h-10 cursor-pointer items-center justify-center rounded-lg border border-gray-300 bg-white px-4 text-sm font-medium text-gray-700 transition-colors hover:bg-gray-50">
        <input
          type="file"
          class="sr-only"
          :accept="mediaAccept[uploadKind]"
          :disabled="mediaUploading"
          @change="handleMediaFile"
        />
        {{ mediaUploading ? '上传中…' : '选择文件并上传' }}
      </label>
    </div>
    <p class="mt-2 text-xs text-gray-500">
      图片 ≤ 20MB，文档 ≤ 100MB，视频 ≤ 500MB；支持 PNG/JPG/WebP、PDF/Office/文本、MP4/WebM/MOV。
      传错文件可点附件行「替换」重新上传，原文件会被清理；类型选错请删除后重新上传。
    </p>

    <p v-if="mediaNotice" class="mt-4 rounded-lg bg-green-50 p-3 text-sm text-green-700">{{ mediaNotice }}</p>
    <p v-if="mediaError" class="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">{{ mediaError }}</p>
    <p v-if="mediaLoading" :class="['mt-4 text-sm', mutedTextClass]">正在读取附件资料…</p>
    <p v-else-if="!mediaList.length" :class="['mt-4 text-sm', mutedTextClass]">
      当前测试项还没有上传图片、文档或视频附件。
    </p>

    <div v-else class="mt-4 grid gap-3">
      <article
        v-for="media in mediaList"
        :key="media.id"
        class="flex flex-col gap-3 rounded-xl border border-gray-200 bg-white p-4 sm:flex-row sm:items-center sm:justify-between"
      >
        <div class="min-w-0">
          <div class="flex flex-wrap items-center gap-2">
            <span class="rounded-full bg-blue-50 px-2 py-0.5 text-xs font-medium text-blue-700">
              {{ mediaKindLabel(media.kind) }}
            </span>
            <p class="truncate text-sm font-medium text-gray-900">{{ media.fileName }}</p>
          </div>
          <p class="mt-1 text-xs text-gray-500">
            {{ formatBytes(media.sizeBytes) }}
            <template v-if="media.createdAt"> · {{ new Date(media.createdAt).toLocaleString('zh-CN') }}</template>
            <template v-if="media.updatedAt && media.updatedAt !== media.createdAt">
              · 替换于 {{ new Date(media.updatedAt).toLocaleString('zh-CN') }}
            </template>
          </p>
        </div>
        <div class="flex shrink-0 flex-wrap gap-2">
          <button
            type="button"
            class="rounded-lg border border-gray-300 bg-white px-3 py-1.5 text-xs font-medium text-gray-700 hover:bg-gray-50 disabled:opacity-50"
            :disabled="previewLoadingId === media.id"
            @click="openMedia(media)"
          >
            {{ previewLoadingId === media.id ? '打开中…' : '在线查看' }}
          </button>
          <label
            v-if="isAdmin || media.uploadedBy === currentUser?.id"
            class="cursor-pointer rounded-lg border border-gray-300 bg-white px-3 py-1.5 text-xs font-medium text-gray-700 hover:bg-gray-50"
            :class="mediaReplacingId === media.id ? 'pointer-events-none opacity-50' : ''"
          >
            <input
              type="file"
              class="sr-only"
              :accept="mediaAccept[media.kind]"
              :disabled="mediaReplacingId === media.id"
              @change="handleReplaceMedia(media, $event)"
            />
            {{ mediaReplacingId === media.id ? '替换中…' : '替换' }}
          </label>
          <button
            type="button"
            class="rounded-lg border border-gray-300 bg-white px-3 py-1.5 text-xs font-medium text-gray-700 hover:bg-gray-50 disabled:opacity-50"
            :disabled="previewLoadingId === `download-${media.id}`"
            @click="downloadMedia(media)"
          >
            下载
          </button>
          <button
            v-if="isAdmin || media.uploadedBy === currentUser?.id"
            type="button"
            class="rounded-lg border border-red-200 bg-red-50 px-3 py-1.5 text-xs font-medium text-red-600 hover:bg-red-100"
            @click="removeMedia(media)"
          >
            删除
          </button>
        </div>
      </article>
    </div>
  </section>

  <section :class="cardClass" class="mb-6 p-6">
    <div class="mb-4 flex items-center justify-between gap-4">
      <h2 class="text-xl font-semibold tracking-tight text-gray-900">官方实测样本</h2>
      <span :class="['text-xs', mutedTextClass]">{{ officialSamples.length }} 条</span>
    </div>
    <div class="max-h-[560px] overflow-auto rounded-xl border border-gray-200">
      <table class="min-w-full divide-y divide-gray-200 text-sm">
        <thead class="sticky top-0 bg-gray-50">
          <tr>
            <th class="px-4 py-3 text-left font-semibold text-gray-900">机型</th>
            <th class="px-4 py-3 text-left font-semibold text-gray-900">实测值</th>
            <th class="px-4 py-3 text-right font-semibold text-gray-900">官方得分</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-gray-100">
          <tr v-for="sample in officialSamples" :key="sample.product" class="hover:bg-gray-50">
            <td class="px-4 py-3 text-gray-900">{{ sample.product }}</td>
            <td class="px-4 py-3 text-gray-700">{{ sample.raw ?? sample.rawText ?? '—' }}</td>
            <td class="px-4 py-3 text-right font-medium text-blue-700">
              {{ sample.score === null ? '—' : sample.score.toFixed(1) }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <Teleport to="body">
    <div
      v-if="previewMedia"
      class="fixed inset-0 z-[100] flex items-center justify-center bg-black/70 p-4"
      role="dialog"
      aria-modal="true"
      :aria-label="previewMedia.media.fileName"
      @click.self="previewMedia = null"
    >
      <div class="max-h-[92vh] w-full max-w-5xl overflow-hidden rounded-2xl bg-white shadow-2xl">
        <div class="flex items-center justify-between gap-4 border-b border-gray-200 px-4 py-3">
          <p class="truncate text-sm font-semibold text-gray-900">{{ previewMedia.media.fileName }}</p>
          <button type="button" class="rounded-lg px-3 py-1.5 text-sm text-gray-600 hover:bg-gray-100" @click="previewMedia = null">
            关闭
          </button>
        </div>
        <div class="flex max-h-[82vh] items-center justify-center overflow-auto bg-gray-950 p-3">
          <img
            v-if="previewMedia.media.kind === 'image'"
            :src="previewMedia.url"
            :alt="previewMedia.media.fileName"
            class="max-h-[78vh] max-w-full object-contain"
          />
          <video
            v-else-if="previewMedia.media.kind === 'video'"
            :src="previewMedia.url"
            class="max-h-[78vh] w-full bg-black"
            controls
            autoplay
          ></video>
        </div>
      </div>
    </div>
  </Teleport>
</template>
