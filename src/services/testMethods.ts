import { cloudErrorMessage, rpcWithRetry } from './cloud';

export interface TestMethodDoc {
  nodeId: string;
  summary: string;
  equipment: string;
  environment: string;
  steps: string;
  dataProcessing: string;
  notes: string;
  updatedAt?: string | null;
}

function unwrap<T>(result: { data: T | null; error: unknown }): T {
  if (result.error) throw result.error;
  if (result.data === null || result.data === undefined) throw new Error('云端返回空结果');
  return result.data;
}

export async function fetchTestMethodDoc(token: string, nodeId: string): Promise<TestMethodDoc> {
  const result = unwrap(
    await rpcWithRetry('app_get_test_method_doc', {
      p_token: token,
      p_node_id: nodeId
    })
  ) as Record<string, unknown>;
  return {
    nodeId: String(result.nodeId ?? nodeId),
    summary: String(result.summary ?? ''),
    equipment: String(result.equipment ?? ''),
    environment: String(result.environment ?? ''),
    steps: String(result.steps ?? ''),
    dataProcessing: String(result.dataProcessing ?? ''),
    notes: String(result.notes ?? ''),
    updatedAt: result.updatedAt ? String(result.updatedAt) : null
  };
}

export async function saveTestMethodDoc(
  token: string,
  nodeId: string,
  doc: Omit<TestMethodDoc, 'nodeId' | 'updatedAt'>
): Promise<TestMethodDoc> {
  const result = unwrap(
    await rpcWithRetry('app_save_test_method_doc', {
      p_token: token,
      p_node_id: nodeId,
      p_content: doc as unknown as Record<string, unknown>
    })
  ) as Record<string, unknown>;
  return {
    nodeId: String(result.nodeId ?? nodeId),
    summary: String(result.summary ?? ''),
    equipment: String(result.equipment ?? ''),
    environment: String(result.environment ?? ''),
    steps: String(result.steps ?? ''),
    dataProcessing: String(result.dataProcessing ?? ''),
    notes: String(result.notes ?? ''),
    updatedAt: result.updatedAt ? String(result.updatedAt) : null
  };
}

export function testMethodErrorMessage(error: unknown, fallback = '测试方法加载失败'): string {
  return cloudErrorMessage(error, fallback);
}
