<script setup lang="ts">
import { ref, watch } from 'vue';
import type { CloudEvaluation } from '../../services/cloud';
import { inputClass, mutedTextClass, primaryButtonClass, secondaryButtonClass } from '../../utils/ui';

const props = defineProps<{
  source: CloudEvaluation;
  defaultEngineer: string;
  submitting?: boolean;
  error?: string;
}>();

const emit = defineEmits<{
  (event: 'cancel'): void;
  (event: 'confirm', payload: {
    brand: string;
    model: string;
    testDate: string;
    engineer: string;
    remark: string;
  }): void;
}>();

function today(): string {
  const now = new Date();
  const month = String(now.getMonth() + 1).padStart(2, '0');
  const day = String(now.getDate()).padStart(2, '0');
  return `${now.getFullYear()}-${month}-${day}`;
}

const brand = ref(props.source.brand ?? '');
const model = ref(`${props.source.model ?? ''} 副本`);
const testDate = ref(today());
const engineer = ref(props.source.engineer || props.defaultEngineer);
const remark = ref(props.source.remark ?? '');

watch(
  () => props.source,
  source => {
    brand.value = source.brand ?? '';
    model.value = `${source.model ?? ''} 副本`;
    testDate.value = today();
    engineer.value = source.engineer || props.defaultEngineer;
    remark.value = source.remark ?? '';
  },
  { immediate: true }
);

function submit() {
  if (!brand.value.trim() || !model.value.trim()) return;
  emit('confirm', {
    brand: brand.value.trim(),
    model: model.value.trim(),
    testDate: testDate.value.trim() || today(),
    engineer: engineer.value.trim() || props.defaultEngineer,
    remark: remark.value.trim()
  });
}
</script>

<template>
  <Teleport to="body">
    <div class="fixed inset-0 z-[100] flex items-center justify-center bg-black/40 p-4" role="dialog" aria-modal="true" aria-labelledby="save-as-title">
      <form class="w-full max-w-lg rounded-2xl border border-gray-200 bg-white p-6 shadow-xl" @submit.prevent="submit">
        <div class="flex items-start justify-between gap-4">
          <div>
            <h2 id="save-as-title" class="text-lg font-semibold text-gray-900">另存为新机型</h2>
            <p :class="['mt-1 text-sm', mutedTextClass]">以当前云端数据为基准创建独立副本，原数据不会被修改。</p>
          </div>
          <button type="button" class="text-sm text-gray-500 hover:text-gray-900" :disabled="submitting" @click="emit('cancel')">关闭</button>
        </div>

        <div class="mt-5 grid gap-4 sm:grid-cols-2">
          <label class="grid gap-2 text-sm">
            <span class="font-medium text-gray-700">品牌 *</span>
            <input v-model="brand" type="text" :class="inputClass" placeholder="品牌" />
          </label>
          <label class="grid gap-2 text-sm">
            <span class="font-medium text-gray-700">型号 *</span>
            <input v-model="model" type="text" :class="inputClass" placeholder="型号" />
          </label>
          <label class="grid gap-2 text-sm">
            <span class="font-medium text-gray-700">测试日期</span>
            <input v-model="testDate" type="date" :class="inputClass" />
          </label>
          <label class="grid gap-2 text-sm">
            <span class="font-medium text-gray-700">测试工程师</span>
            <input v-model="engineer" type="text" :class="inputClass" placeholder="工程师" />
          </label>
          <label class="grid gap-2 text-sm sm:col-span-2">
            <span class="font-medium text-gray-700">备注</span>
            <textarea v-model="remark" rows="3" :class="inputClass" placeholder="可选备注" />
          </label>
        </div>

        <p v-if="error" class="mt-4 rounded-lg bg-red-50 p-3 text-sm text-red-600">{{ error }}</p>

        <div class="mt-6 flex justify-end gap-3">
          <button type="button" :class="secondaryButtonClass" :disabled="submitting" @click="emit('cancel')">取消</button>
          <button type="submit" :class="primaryButtonClass" :disabled="submitting || !brand.trim() || !model.trim()">
            {{ submitting ? '创建中…' : '创建副本并修改' }}
          </button>
        </div>
      </form>
    </div>
  </Teleport>
</template>
