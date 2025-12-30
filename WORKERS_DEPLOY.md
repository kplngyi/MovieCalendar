# ☁️ Cloudflare Workers + Pages 部署指南

本指南介绍如何将电影播放日程订阅系统部署到 Cloudflare Workers 和 Pages。

## 🎯 架构说明

- **前端**: 静态 HTML 部署到 Cloudflare Pages
- **后端 API**: Workers 处理 `/api/movies` 和 `/calendar.ics`
- **数据存储**: Cloudflare KV 存储电影数据
- **优势**: 全球边缘计算、自动扩展、完全无服务器

## 📋 前置要求

1. **Cloudflare 账号**（免费）：https://dash.cloudflare.com/sign-up
2. **Node.js 和 npm**：用于安装 Wrangler CLI
3. **Wrangler CLI**：Cloudflare 官方部署工具

### 安装 Wrangler

```bash
npm install -g wrangler
```

验证安装：
```bash
wrangler --version
```

### 登录 Cloudflare

```bash
wrangler login
```

这会打开浏览器进行授权。

## 🚀 快速部署（推荐）

### 步骤 1: 部署 Workers（后端 API）

```bash
./deploy-workers.sh
```

这个脚本会自动：
- ✅ 创建 KV 命名空间
- ✅ 上传电影数据
- ✅ 部署 Workers
- ✅ 显示访问 URL

记下显示的 Workers URL（例如：`https://movie-calendar.your-account.workers.dev`）

### 步骤 2: 部署 Pages（前端）

```bash
./deploy-pages.sh
```

按提示输入上一步的 Workers URL。脚本会自动：
- ✅ 配置 API 路由
- ✅ 部署静态文件到 Pages
- ✅ 显示访问 URL

### 步骤 3: 访问应用

打开 Pages URL，您的应用现在已经全球可访问了！

## 📝 手动部署

如果自动脚本遇到问题，可以手动执行：

### 1. 创建 KV 命名空间

```bash
wrangler kv:namespace create MOVIES_KV
```

复制输出的 `id`，更新 `wrangler.toml`：

```toml
[[kv_namespaces]]
binding = "MOVIES_KV"
id = "YOUR_KV_NAMESPACE_ID"  # 粘贴这里
```

### 2. 上传电影数据

```bash
wrangler kv:key put --namespace-id="YOUR_KV_NAMESPACE_ID" "movies" --path="data/movies.json"
```

### 3. 部署 Workers

```bash
wrangler deploy
```

记下显示的 URL。

### 4. 准备 Pages 文件

创建临时目录：
```bash
mkdir -p deploy_temp
cp -r static/* deploy_temp/
```

创建 `deploy_temp/_redirects`：
```
/api/* https://YOUR-WORKERS-URL.workers.dev/api/:splat 200
/calendar.ics https://YOUR-WORKERS-URL.workers.dev/calendar.ics 200
```

### 5. 部署 Pages

```bash
npx wrangler pages deploy deploy_temp --project-name=movie-calendar
```

## 🔄 更新电影数据

当您修改 `data/movies.json` 后，只需更新 KV 存储：

### 方法 1: 使用脚本（推荐）

```bash
node update-movies.js
```

### 方法 2: 手动更新

```bash
wrangler kv:key put --namespace-id="YOUR_KV_ID" "movies" --path="data/movies.json"
```

**注意**: 更新后无需重新部署，更改会立即生效！

## 🌐 配置自定义域名

### Workers 域名

1. 登录 [Cloudflare Dashboard](https://dash.cloudflare.com)
2. 进入 Workers & Pages
3. 选择 `movie-calendar`
4. 点击 Settings → Triggers → Custom Domains
5. 添加域名（如 `api.your-domain.com`）

更新 `wrangler.toml`：
```toml
[env.production.routes]
pattern = "api.your-domain.com/*"
zone_name = "your-domain.com"
```

### Pages 域名

1. 在 Cloudflare Dashboard 中选择你的 Pages 项目
2. 点击 Custom domains
3. 添加域名（如 `movies.your-domain.com`）

然后更新 `deploy_temp/_redirects` 中的 Workers URL 为自定义域名。

## 📊 监控和日志

### 查看 Workers 日志

实时查看请求日志：
```bash
wrangler tail
```

### 查看 Pages 部署

```bash
wrangler pages deployments list --project-name=movie-calendar
```

### Cloudflare Dashboard

访问 https://dash.cloudflare.com 查看：
- 📈 请求量统计
- 🌍 全球流量分布
- ⚡ 性能指标
- 🛡️ 安全事件

## 🎛️ 环境管理

### 开发环境测试

本地测试 Workers：
```bash
wrangler dev
```

访问 http://localhost:8787

### 生产环境部署

部署到生产环境：
```bash
wrangler deploy --env production
```

## 💰 成本说明

### 免费额度（足够个人使用）

**Workers:**
- ✅ 100,000 请求/天
- ✅ CPU 时间不限
- ✅ 所有功能

**Pages:**
- ✅ 500 次构建/月
- ✅ 无限带宽
- ✅ 无限请求

**KV:**
- ✅ 100,000 读取/天
- ✅ 1,000 写入/天
- ✅ 1 GB 存储

### 付费版本

如果超出免费额度：
- Workers: $5/月 起
- KV: $0.50/GB/月 存储
- Pages: 免费保持不变

## 🔒 安全配置

### 1. 启用 WAF（Web 应用防火墙）

在 Cloudflare Dashboard:
- Security → WAF → Create rule
- 添加规则保护 API 端点

### 2. 速率限制

创建 Workers 中间件：
```javascript
// 简单的速率限制
const RATE_LIMIT = 100; // 每分钟请求数

async function rateLimit(request, env) {
  const ip = request.headers.get('CF-Connecting-IP');
  const key = `rate_limit:${ip}`;
  
  const count = await env.MOVIES_KV.get(key);
  if (count && parseInt(count) > RATE_LIMIT) {
    return new Response('Too Many Requests', { status: 429 });
  }
  
  await env.MOVIES_KV.put(key, (parseInt(count || 0) + 1).toString(), {
    expirationTtl: 60
  });
  
  return null;
}
```

### 3. CORS 配置

已在 `workers/index.js` 中配置，可根据需要调整：
```javascript
const corsHeaders = {
  'Access-Control-Allow-Origin': 'https://your-domain.com', // 限制来源
  'Access-Control-Allow-Methods': 'GET, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
};
```

## 🐛 故障排除

### 问题 1: Workers 部署失败

**错误**: `Error: Not authenticated`

**解决**:
```bash
wrangler logout
wrangler login
```

### 问题 2: KV 数据未找到

**错误**: API 返回空数据

**解决**:
```bash
# 检查 KV 数据
wrangler kv:key list --namespace-id="YOUR_KV_ID"

# 重新上传
wrangler kv:key put --namespace-id="YOUR_KV_ID" "movies" --path="data/movies.json"
```

### 问题 3: Pages 无法访问 API

**错误**: 404 或 CORS 错误

**解决**: 检查 `_redirects` 文件配置是否正确，确保 Workers URL 准确。

### 问题 4: 中文乱码

**解决**: 确保所有响应都设置了正确的字符集：
```javascript
'Content-Type': 'application/json; charset=utf-8'
```

## 📚 项目结构

```
MovieCalendar/
├── workers/
│   └── index.js              # Workers 脚本（后端 API）
├── static/
│   └── index.html            # 前端页面
├── data/
│   └── movies.json           # 电影数据
├── wrangler.toml             # Workers 配置
├── deploy-workers.sh         # Workers 部署脚本
├── deploy-pages.sh           # Pages 部署脚本
└── update-movies.js          # 数据更新工具
```

## 🎯 最佳实践

### 1. 数据更新策略

- 使用 `update-movies.js` 脚本更新数据
- 保留 `movies.json` 作为数据源
- 可以设置 GitHub Actions 自动同步

### 2. 版本控制

```bash
# .gitignore
node_modules/
.wrangler/
deploy_temp/
*.log
```

### 3. CI/CD 集成

创建 `.github/workflows/deploy.yml`：
```yaml
name: Deploy to Cloudflare

on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
      - run: npm install -g wrangler
      - run: ./deploy-workers.sh
        env:
          CLOUDFLARE_API_TOKEN: ${{ secrets.CLOUDFLARE_API_TOKEN }}
```

## 🆘 获取帮助

- 📖 [Cloudflare Workers 文档](https://developers.cloudflare.com/workers/)
- 📖 [Cloudflare Pages 文档](https://developers.cloudflare.com/pages/)
- 📖 [Wrangler CLI 文档](https://developers.cloudflare.com/workers/wrangler/)
- 💬 [Cloudflare 社区](https://community.cloudflare.com/)

## ✅ 部署检查清单

部署前检查：
- [ ] 已安装 Node.js 和 npm
- [ ] 已安装 Wrangler CLI
- [ ] 已登录 Cloudflare 账号
- [ ] `data/movies.json` 格式正确

部署后验证：
- [ ] Workers API 可访问
- [ ] Pages 前端可访问
- [ ] 电影列表显示正常
- [ ] 日历订阅功能正常
- [ ] 中文显示正确

## 🎉 完成！

恭喜！您的电影播放日程订阅系统现在已经部署到 Cloudflare 全球网络上了！

**优势总结：**
- ⚡ 极快的全球访问速度
- 🌍 自动的全球 CDN 分发
- 💰 慷慨的免费额度
- 🔒 内置的 DDoS 防护
- 📊 实时的性能监控
- 🚀 无需维护服务器

祝使用愉快！🎬
