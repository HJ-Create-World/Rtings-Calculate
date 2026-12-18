# 测试方法媒体资料库

## 已实现方案

采用“管理员一次授权、全员共享应用级云存储能力”的模式：

```text
管理员在「系统管理 → 云存储授权」连接一次平台存储账号
  → 平台 OAuth 会话加密保存到云库 app_platform_sessions
  → 普通工程师继续使用本系统账号（不需要登录平台账号）
  → Node 后端校验 app 登录态与 test_method 权限
  → 后端用平台会话签发上传 URL / 生成短期查看链接
  → 文件存入 WorkBuddy 云存储 runtime 桶
  → 元数据写入 test_method_media 表
```

## 测试方法正文

- 云端表 `test_method_docs` 按 `node_id` 保存结构化测试方法：
  - `summary` 测试目的与评分口径
  - `equipment` 测试设备
  - `environment` 测试环境
  - `steps` 测试步骤
  - `data_processing` 数据处理
  - `notes` 备注与风险
- RPC：`app_get_test_method_doc(p_token, p_node_id)`、`app_save_test_method_doc(p_token, p_node_id, p_content)`
- 非 `test_method` 权限账号不可访问测试方法页。

## 媒体附件数据模型

### test_method_media

| 字段 | 用途 |
|---|---|
| `id` | 附件 ID |
| `node_id` | 所属测试项 |
| `kind` | `image` / `document` / `video` |
| `storage_path` | 云存储对象路径 |
| `file_name` | 原始文件名（清洗后） |
| `mime_type` | MIME 类型 |
| `size_bytes` | 文件大小 |
| `uploaded_by` | 上传人（本系统用户 ID） |
| `created_at` | 上传时间 |
| `updated_at` | 最近替换时间（未替换时等于上传时间） |

### app_platform_sessions

- 单行配置，`id = 'workbuddy'`
- 只保存 AES-256-GCM 加密后的平台授权会话
- Node 后端通过服务端密钥 RPC 读取，前端不可读取
- 管理员断开授权时清空

## 存储路径

```text
shared/<平台授权账号UID>/test-methods/<nodeId>/<uuid>-<safeFileName>
```

- 浏览器不直接持有平台账号会话
- 上传使用后端签发的短时签名 URL，文件直传对象存储
- 在线查看/下载使用后端生成的短时签名 URL
- 替换附件：先上传新文件，再由后端校验本人或管理员、更新元数据并清理旧对象；新文件类型需与原附件一致
- 删除附件时同时校验本系统权限并清理对象存储

## 上传限制

| 类型 | 允许格式 | 大小上限 |
|---|---|---:|
| 图片 | PNG / JPG / WebP / GIF | 20 MB |
| 文档 | PDF / Word / Excel / PowerPoint / TXT / CSV / ZIP | 100 MB |
| 视频 | MP4 / WebM / MOV / MKV / OGG | 500 MB |

## 权限规则

- 只有具备 `test_method` 权限的账号可查看与上传
- 只有上传人本人或系统管理员可替换或删除附件
- 替换文件需与原附件类型（图片/文档/视频）一致；类型选错或要改类型时，先删除再重新上传
- 替换成功后旧文件对象自动清理；替换失败时新上传的对象做尽力清理
- 普通工程师无需平台账号
- 管理员只需完成一次云存储授权；访问凭证过期时 SDK 会使用 refresh token 自动续期并回写加密表，界面上显示的是当前访问凭证有效期，不代表整个授权只有这么久
- 授权保持时间由平台的 refresh token 生命周期决定；平台未公开固定天数，账号被撤销授权、修改密码或 refresh token 失效时才需要重新连接
- 平台会话过期后重新连接即可
- 断开云存储授权后，附件列表仍可见但无法上传或生成访问链接，需管理员重新连接

## 接口清单

```text
GET    /api/platform-session/status     管理员查看授权状态
GET    /api/platform-session/config     管理员获取 OAuth 公共配置
POST   /api/platform-session            管理员保存加密会话
DELETE /api/platform-session            管理员断开授权

POST   /api/test-method-media/sign-upload   校验权限并签发上传 URL
POST   /api/test-method-media               上传完成后登记元数据
POST   /api/test-method-media/:id/url       生成短时在线查看/下载链接
PUT    /api/test-method-media/:id           替换附件文件（本人或管理员，类型需一致）
DELETE /api/test-method-media/:id           删除自己的附件（管理员可删任意）
```

## 云库 RPC

```text
app_list_test_method_media(p_token, p_node_id)
app_add_test_method_media(p_token, p_node_id, p_kind, p_storage_path, p_file_name, p_mime_type, p_size_bytes)
app_get_test_method_media(p_token, p_media_id)
app_replace_test_method_media(p_token, p_media_id, p_storage_path, p_file_name, p_mime_type, p_size_bytes)
app_delete_test_method_media(p_token, p_media_id)
app_platform_session_get(p_server_secret)
app_platform_session_put(p_server_secret, p_session_enc)
app_platform_session_delete(p_server_secret)
```
