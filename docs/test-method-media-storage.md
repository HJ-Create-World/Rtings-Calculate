# 测试方法媒体资料库设计

## 当前已完成

- 新增云端表 `test_method_docs`，按 `node_id` 保存结构化测试方法：
  - `summary` 测试目的与评分口径
  - `equipment` 测试设备
  - `environment` 测试环境
  - `steps` 测试步骤
  - `data_processing` 数据处理
  - `notes` 备注与风险
- 新增 RPC：
  - `app_get_test_method_doc(p_token, p_node_id)`
  - `app_save_test_method_doc(p_token, p_node_id, p_content)`
- 测试方法页按当前选中的测试项读取/编辑/保存，非 `test_method` 权限账号不可访问。

## 媒体附件目标

后续需要在测试方法正文之外支持图片、文档与视频资料：

| 类型 | 预览方式 | 下载 |
|---|---|---|
| 图片（PNG/JPG/WebP） | `<img>` 内联预览 | 原文件下载 |
| 文档（PDF/DOCX/XLSX/PPTX 等） | PDF 新窗口预览；Office 文档走在线文档能力或提供下载 | 原文件下载 |
| 视频（MP4/WebM/MOV 等） | `<video controls>` 或新标签页 | 原文件下载 |

目标存储采用对象存储，不把大文件编码进数据库。推荐单文件限制：

| 类型 | 建议大小上限 |
|---|---:|
| 图片 | 20 MB |
| 文档 | 100 MB |
| 视频 | 500 MB（后续按实际配额调整） |

## 推荐数据模型

```sql
CREATE TABLE public.test_method_media (
  id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  node_id text NOT NULL,
  kind text NOT NULL CHECK (kind IN ('image','document','video')),
  storage_path text NOT NULL,
  file_name text NOT NULL,
  mime_type text NOT NULL,
  size_bytes bigint NOT NULL,
  uploaded_by uuid NOT NULL,
  created_at timestamptz NOT NULL DEFAULT now()
);
```

对象存储路径建议：

```text
shared/<uploader_user_id>/test-methods/<slug(node_id)>/<uuid>-<sanitized_file_name>
```

- 仅登录用户可读 `shared/...`
- 上传人可写/删除自己的附件
- 下载使用短时签名 URL，时间不写死，默认 600 秒
- 文件名必须清洗路径分隔符、`..`、控制字符
- 前端/服务端双重校验 MIME 与大小

## 当前阻塞点

已确认云服务环境存在云存储目录结构（`users` / `shared`）。但当前项目使用**自定义账号会话**，而 WorkBuddy 云存储 SDK 上传/签名接口要求**云认证会话**（WorkBuddy Cloud Auth）。因此直接调用 `cloud.storage.upload` 会返回 `MISSING_CREDENTIALS`。

媒体上传需要先决定以下三种桥接方案之一：

1. **增加一次云存储授权登录**：用户进入测试方法页时按需完成平台账号授权，之后可上传；体验多一步授权
2. **平台提供应用级存储签名网关**：由可信服务端为当前账号签发短时上传/下载 URL
3. **独立对象存储服务**：例如腾讯云 COS/OSS，账号密钥存服务端，不由前端持有

在完成登录态桥接前，不把图片/视频塞进数据库或本地磁盘来伪装云端存储。

## 下一步开发顺序

1. 确定云存储鉴权方案
2. 建 `test_method_media` 表与 metadata RPC
3. 接入对象存储上传 SDK 与签名 URL
4. 增加图片/视频/文档上传、预览、下载、删除交互
5. 按 4 类账号权限做上传/删除隔离测试
