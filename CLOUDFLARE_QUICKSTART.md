# 🚀 Cloudflare 部署速查

## 一键部署

```bash
# 1. 安装依赖
npm install -g wrangler

# 2. 登录
wrangler login

# 3. 部署 Workers（后端）
./deploy-workers.sh

# 4. 部署 Pages（前端）
./deploy-pages.sh
```

## 常用命令

```bash
# 更新电影数据
node update-movies.js

# 本地测试 Workers
wrangler dev

# 查看实时日志
wrangler tail

# 查看部署列表
wrangler deployments list
```

## 文件说明

- `workers/index.js` - 后端 API 逻辑
- `wrangler.toml` - Workers 配置
- `static/index.html` - 前端页面
- `data/movies.json` - 电影数据

## 访问地址

- Workers: `https://movie-calendar.YOUR-ACCOUNT.workers.dev`
- Pages: `https://movie-calendar.pages.dev`

## 详细文档

查看 [WORKERS_DEPLOY.md](WORKERS_DEPLOY.md) 获取完整部署指南。
