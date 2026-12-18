# 云应用 / 云服务 / 云存储接入实践

> 从 Rtings Calculate 项目的实际落地过程沉淀，适用于后续同类 Web 应用。
> 目标：应用部署在平台 Node 运行时，数据走云数据库，文件走云存储，普通用户只使用系统自己的账号。

## 1. 总体架构

```text
用户浏览器
  ├─ Vue 前端（静态资源）
  │    ├─ 自定义账号登录 / 业务页面 / 主题 / 文件上传 UI
  │    └─ X-App-Token 调用自家 Node /api
  │
  └─ Node HTTP 服务（同域名）
       ├─ 静态资源：server/static
       ├─ 自家 API：/api/auth/* /api/ai/* /api/platform-session/* /api/test-method-media/*
       ├─ 业务权限：app_users / app_sessions / RPC
       └─ 平台云服务 SDK
            ├─ 云数据库 RPC
            ├─ 外部模型 API（可选）
            └─ 云存储（依赖管理员授权的平台会话）
```

核心原则：

1. **普通用户只用系统账号**，不登录平台账号。
2. **云数据库与云存储都属于应用级能力**，但访问鉴权方式不同。
3. **浏览器不持有平台长期会话或对象存储密钥**。
4. **文件只存对象存储，数据库只存元数据**。
5. **所有服务端权限都在后端或 SECURITY DEFINER RPC 里校验，不能只靠前端隐藏按钮**。

---

## 2. 云应用部署

### 2.1 应用形态

当项目既需要自定义页面，又需要隐藏平台会话、签发上传 URL、做限流时，部署成 **Node HTTP 服务**，不要只发布纯静态站点。

`package.json`：

```json
{
  "type": "module",
  "scripts": {
    "build": "vue-tsc --noEmit && vite build",
    "start": "node server/index.mjs"
  }
}
```

Node 服务必须：

- 监听 `process.env.PORT || 3000`
- 绑定 `0.0.0.0`
- 同时提供静态页面和 `/api/*`

### 2.2 构建产物路径

Vite 默认 `dist/` 通常被 `.gitignore` / 发布流程忽略，Node 服务线上会找不到 `dist/index.html`。

本项目处理：

```ts
// vite.config.ts
export default defineConfig({
  build: {
    outDir: 'server/static',
    emptyOutDir: true
  }
})
```

Node 直接从 `server/static/` 读静态文件。

错误现象：

```json
{"error":"ENOENT: no such file or directory, open '/workspace/dist/index.html'"}
```

### 2.3 发布参数

```text
language: node
installCmd: npm install
startCmd: npm start
```

发布时必须继续复用**同一个 applicationId**，否则云端 Origin 会变化，登录和数据库 RPC 都可能失效。

---

## 3. 云服务接入

### 3.1 先 inspect，再 activate

1. `inspect` 确认应用存在及云服务状态
2. `activate`（`applicationMode: "reuse"`）拿到 `publicConfig`
3. `publicConfig` 中一般包含：
   - `endpoint`
   - `publishableKey`
   - `oauthRelayBaseUrl`

初始化 SDK：

```ts
import { createWorkBuddyCloud } from '@tencent-ai/workbuddy-cloud-sdk';

const cloud = createWorkBuddyCloud({
  endpoint: publicConfig.endpoint,
  oauthRelayBaseUrl: publicConfig.oauthRelayBaseUrl,
  publishableKey: publicConfig.publishableKey
});
```

### 3.2 自定义账号体系

云服务的 Auth 模块与项目自己的账号体系不一定要混用。

本项目使用自定义账号表：

```text
app_users
  id / account / employee_no / name / password_hash
  role(admin|engineer|user)
  status(active|banned)
  permissions(data_view, score_entry, test_method)

app_sessions
  user_id / token_hash / expires_at / revoked_at
```

安全约定：

- 密码用 `crypt(..., gen_salt('bf', 12))`
- 前端只拿随机 token，不拿密码 hash
- 数据库只存 token 的 SHA-256 hash
- 登录时撤销该用户旧会话
- 所有业务 RPC 都通过 `app_session_user(p_token)` 校验用户身份
- 服务端专用 RPC 额外校验 `p_server_secret`

### 3.3 服务端专用 RPC

需要后端访问、前端不可直接调用的函数，用独立 server secret 参数校验：

```sql
app_xxx(p_server_secret text, ...)
```

服务端密钥：

- 放在 `server/secrets.mjs` 或部署环境变量
- 不提交 Git
- 数据表里的 hash/加密结果不暴露给前端
- 云库 RPC 不把原始密钥返回给浏览器

### 3.4 网关与请求头（重要坑）

**平台网关可能会覆盖或替换 `Authorization` 头。**

症状：

- 用系统账号 token 调自家 `/api/*`
- Node 后端拿到错误的 Authorization
- 接口误报“登录状态已过期”
- 本地 `/api/*` 正常，线上失败

解决：

- 前端请求同时发送 `X-App-Token: <appToken>`
- 后端优先读 `X-App-Token`，`Authorization: Bearer` 只做兼容兜底
- 云 SDK 调模型/第三方服务的 `Authorization` 是另一回事，不要混用

推荐：

```ts
headers: {
  'Content-Type': 'application/json',
  'X-App-Token': appToken,
  Authorization: `Bearer ${appToken}`
}
```

### 3.5 502 / 冷启动重试

云端 RPC 首次请求可能 5~10 秒，偶发 502/503/504。

处理：

- 后端/前端 RPC 封装统一重试 2 次，退避 400ms / 800ms
- 只对 gateway / 5xx / network 重试
- 权限错误、业务错误、capability 错误不重试
- 管理页数据用 `Promise.allSettled`，一项失败不要拖垮整页
- 大数据快照/详情按需加载，不要页面首屏一次拉全量

### 3.6 登录与注册接口

登录/注册走 Node `/api/auth/*`，而不是浏览器直接打 RPC：

- 服务端按 `IP + 账号` 做限流
- 登录失败 15 分钟 8 次，注册 15 分钟 5 次
- 返回自定义错误文案
- 只接受白名单输入字段

---

## 4. 云存储接入（关键）

### 4.1 为什么不能直接浏览器上传

WorkBuddy 云存储 SDK 的 `cloud.storage.upload` / `createSignedUploadUrl` / `list` 依赖 **Cloud Auth 会话**（`cloud.auth.getAccessToken()`）。

如果项目使用自定义账号，浏览器直接调用会出现：

```text
MISSING_CREDENTIALS
StorageApiError 401
```

或者无会话访问出现：

```text
STORAGE_BUCKET_NOT_FOUND (404)
```

所以：**自定义账号 ≠ 云存储可写账号**。

### 4.2 推荐方案：管理员一次 OAuth 授权 + 服务端代理签名

这是 B 方案的可落地实现，也是其它项目可直接复用的模式。

```text
管理员（只需一次）
  → 系统管理 → 云存储授权 → 连接云存储账号
  → 平台 OAuth（WorkBuddy 账号）
  → 前端拿到 cloud.auth session
  → POST /api/platform-session
  → Node 将 session 加密写入 app_platform_sessions

普通用户（永久使用系统账号）
  → 登录系统（app_users）
  → 上传：POST /api/test-method-media/sign-upload（X-App-Token）
  → Node 校验系统权限
  → Node 用平台 session 调云存储 createSignedUploadUrl
  → 浏览器用返回的签名直传
  → POST /api/test-method-media 登记元数据

查看/下载
  → Node 用平台 session 生成短时 signed URL
  → 浏览器打开/下载
```

### 4.3 会话持久化

`app_platform_sessions` 表：

```sql
CREATE TABLE public.app_platform_sessions (
  id text PRIMARY KEY,
  session_enc text NOT NULL,
  updated_at timestamptz NOT NULL DEFAULT now()
);
```

- `id = 'workbuddy'` 单行
- `session_enc` 使用 AES-256-GCM 加密
- 加密 key 从服务端长期密钥派生（不要用可猜测字符串，不要提交 Git）
- 服务端启动时读取并解密到内存
- SDK 自动刷新 access token 时，通过自定义 storage `setItem` 回调把新会话重新加密写回云库
- 断开授权则清空这一行

会话刷新说明：

```text
accessToken：短期有效，过期前由 SDK 自动 refresh
refreshToken：由平台生命周期决定，平台不公开固定天数
```

后端应实现自定义 `serverSessionStorage` 提供给 SDK：

```ts
const cloud = createWorkBuddyCloud({
  endpoint,
  oauthRelayBaseUrl,
  publishableKey,
  storage: serverSessionStorage, // 同步读内存缓存，异步回写加密表
  fetch: (input, init = {}) => {
    const headers = new Headers(init.headers);
    if (!headers.has('Origin')) headers.set('Origin', new URL(endpoint).origin);
    return fetch(input, { ...init, headers });
  }
});
```

### 4.4 管理员 OAuth 连接流程

1. 管理员登录系统
2. 前端读取 `GET /api/platform-session/config`（只返回公开 endpoint/key）
3. 前端用临时 SDK client（`storage: sessionStorage`）调用：

```ts
await cloud.auth.signInWithOAuth({
  provider: 'workbuddy',
  redirectTo: // 当前页面去掉 hash、code、state、provider 后的 URL
})
```

4. 回调页 URL 带 `code` / `state` / `provider`：
   - 必须在路由守卫前处理，否则会先被踢回登录页并丢参数
   - 调 `cloud.auth.handleWorkBuddyCallback()`
   - 拿到 `cloud.auth.getSession()` 后 POST 给后端
   - 清除浏览器 `sessionStorage` 里的临时平台会话
   - 清理 URL 中的 OAuth 参数

### 4.5 存储路径与文件规则

本项目测试方法附件路径：

```text
shared/<平台授权账号UID>/test-methods/<nodeId>/<uuid>-<safeFileName>
```

必须：

- 文件名 `basename` + 去除 `\ / : * ? " < > |` 和控制字符
- 限制长度
- 限制 MIME 白名单
- 按 `image/document/video` 分别限制大小
- 上传完成后再 `exists` 校验，然后写数据库元数据
- 元数据与对象存储路径分离
- 删除附件时先通过 RPC 校验“本人或管理员”，再删元数据并清理对象
- 替换附件时先上传新对象，再校验“本人或管理员”并更新元数据，成功后清理旧对象；新文件类型需与原附件一致

本项目限制：

| 类型 | 上限 |
|---|---:|
| image | 20 MB |
| document | 100 MB |
| video | 500 MB |

### 4.6 存储相关 API

```text
GET    /api/platform-session/status
GET    /api/platform-session/config
POST   /api/platform-session
DELETE /api/platform-session

POST   /api/test-method-media/sign-upload
POST   /api/test-method-media
POST   /api/test-method-media/:id/url
PUT    /api/test-method-media/:id
DELETE /api/test-method-media/:id
```

### 4.7 存储相关云库 RPC

```text
app_platform_session_get(p_server_secret)
app_platform_session_put(p_server_secret, p_session_enc)
app_platform_session_delete(p_server_secret)

app_list_test_method_media(p_token, p_node_id)
app_add_test_method_media(p_token, p_node_id, p_kind, p_storage_path, p_file_name, p_mime_type, p_size_bytes)
app_get_test_method_media(p_token, p_media_id)
app_replace_test_method_media(p_token, p_media_id, p_storage_path, p_file_name, p_mime_type, p_size_bytes)
app_delete_test_method_media(p_token, p_media_id)
```

---

## 5. 排错手册

| 现象 | 根因 | 处理 |
|---|---|---|
| `MISSING_CREDENTIALS` | 自定义账号没有 Cloud Auth 会话，直接调 `cloud.storage` | 用管理员一次授权 + 服务端会话 |
| `STORAGE_BUCKET_NOT_FOUND` / 无会话 404 | 没带平台会话访问 storage | 同上 |
| 线上自家 `/api/*` 返回“登录状态已过期” | 网关覆盖 Authorization | 前端发 `X-App-Token`，后端优先读它 |
| 线上页面显示 `ENOENT /workspace/dist/index.html` | 构建产物目录被忽略或未上传 | Vite `outDir` 改到 `server/static` |
| 502 / 首次加载很慢 | 云端冷启动或网关波动 | RPC 重试 + 懒加载大快照 + 部分成功渲染 |
| OAuth 回调后没登录/丢参数 | 路由守卫先把 code/state 清掉 | 在 app mount 前处理 callback |
| 会话过期后反复要求重新连接 | accessToken 到期，但 refreshToken 仍有效 | 确认 SDK 自动 refresh 写回云库；展示时区分 accessToken 到期与授权到期 |
| 管理员连接授权时报错 | 后端看不到平台配置/会话，或先被自家鉴权拦截 | 先检查 `/api/platform-session/status`，再查 `X-App-Token` 和管理员 token |
| 断开授权后附件打不开 | 平台会话被清，signed URL 无法签发 | 管理员重新连接 |
| 图片/视频直接塞数据库 | 大文件膨胀，备份/查询都变慢 | 对象存储存文件，数据库只存元数据 |

---

## 6. 新项目复用清单

### 应用与部署
- [ ] 确认是否需要 Node 运行时（隐藏会话、代理上传、服务端鉴权）
- [ ] `package.json` 配置 `start`
- [ ] Vite `outDir` 使用不会被发布忽略的目录
- [ ] Node 服务监听 `PORT` 和 `0.0.0.0`
- [ ] 静态资源和 `/api/*` 同域

### 云服务
- [ ] `inspect` → `activate reuse` 拿 `publicConfig`
- [ ] SDK 只初始化一次
- [ ] RPC 统一重试 502/503/504
- [ ] 自定义账号表 + 会话表 + 权限字段
- [ ] 服务端专用 RPC 使用 server secret
- [ ] 登录/注册后端限流
- [ ] 自家 API 使用 `X-App-Token`，不依赖 Authorization

### 云存储
- [ ] 管理员一次 OAuth 连接平台账号
- [ ] 平台 session 加密存储，不提交密钥
- [ ] `app_platform_sessions` RPC 只允许带 server secret 调用
- [ ] 上传前校验系统账号 + 模块权限
- [ ] signed upload URL 直传
- [ ] 上传后校验对象存在再写元数据
- [ ] 查看/下载生成短时 signed URL
- [ ] 替换附件校验本人/管理员，更新元数据后清理旧对象
- [ ] 删除附件校验本人/管理员
- [ ] 限制 MIME、大小、文件名清洗
- [ ] 普通用户不登录平台账号

---

## 7. 本项目参考文件

| 文件 | 作用 |
|---|---|
| `server/platformSession.mjs` | 平台会话加密存取、SDK serverSessionStorage、云存储客户端 |
| `server/mediaService.mjs` | 上传签名、上传确认、查看链接、删除 |
| `server/index.mjs` | API 路由、管理员校验、鉴权头解析 |
| `server/authService.mjs` | 系统登录/注册、限流、当前用户校验 |
| `src/services/platformSession.ts` | 管理员 OAuth 连接和回调处理 |
| `src/services/testMethods.ts` | 测试方法正文与附件前端 API |
| `src/components/admin/PlatformStoragePanel.vue` | 管理员云存储授权面板 |
| `docs/test-method-media-storage.md` | 测试方法附件数据模型与接口 |
| `docs/cloud-auth-schema.sql` | 云库表与 RPC 契约 |
| `docs/project-log.md` | 完整决策与踩坑时间线 |

## 8. 一句话结论

**如果后续项目使用自定义账号，又要用平台云存储，直接走“管理员一次 OAuth 授权 → 服务端加密保存平台会话 → 后端为普通用户签发上传/查看 URL”的模式；不要让每个业务用户登录平台账号，也不要把文件存数据库。**
