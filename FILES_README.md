# 📦 项目文件说明

## Cloudflare Workers 部署相关文件

本项目已完成 Cloudflare Workers + Pages 架构改造。以下是新增的文件：

### 核心文件

#### `workers/index.js`
- Cloudflare Workers 脚本（后端 API）
- 处理 `/api/movies` 和 `/calendar.ics` 端点
- 从 KV 存储读取数据并生成响应
- 支持 CORS 和错误处理

#### `wrangler.toml`
- Workers 配置文件
- 定义 KV 命名空间绑定
- 配置部署选项和环境

### 部署脚本

#### `deploy-workers.sh`
- 自动部署 Workers 的 Bash 脚本
- 自动创建 KV 命名空间
- 上传电影数据
- 执行部署

#### `deploy-pages.sh`
- 自动部署 Pages 的 Bash 脚本
- 配置 API 路由重定向
- 部署静态前端

#### `update-movies.js`
- Node.js 脚本，用于更新 KV 存储中的电影数据
- 验证 JSON 格式
- 自动上传到 Cloudflare

### 文档

#### `WORKERS_DEPLOY.md`
- 完整的 Cloudflare Workers + Pages 部署指南
- 包含手动和自动部署方法
- 故障排除和最佳实践

#### `CLOUDFLARE_QUICKSTART.md`
- 快速参考指南
- 常用命令列表

#### `CLOUDFLARE_DEPLOY.md`
- 多种 Cloudflare 部署方案对比
- 包括 Tunnel、Workers、VPS 方案

#### `package.json`
- npm 脚本配置
- Wrangler 依赖管理

## 原有文件（保持兼容）

### Python FastAPI 版本

所有原有文件保持不变，仍然可以本地运行：

- `app/` - FastAPI 应用代码
- `data/movies.json` - 电影数据源
- `static/index.html` - 前端页面（兼容两种部署方式）
- `requirements.txt` - Python 依赖

### 运行脚本

- `run.sh` / `run.bat` - 本地运行脚本
- `manage_movies.py` - 电影数据管理工具
- `test_app.py` - 单元测试

### Docker

- `Dockerfile` - Docker 镜像构建
- `docker-compose.yml` - Docker Compose 配置

## 使用建议

### 开发环境
推荐使用本地 FastAPI 版本：
```bash
source .venv/bin/activate
uvicorn app.main:app --reload
```

### 生产环境
推荐使用 Cloudflare Workers：
```bash
./deploy-workers.sh
./deploy-pages.sh
```

## 数据管理

两种部署方式共用同一个数据源：`data/movies.json`

- **本地/Docker**: 直接读取 JSON 文件
- **Cloudflare**: 通过 `update-movies.js` 同步到 KV 存储

更新数据后：
- 本地：自动生效（--reload 模式）
- Cloudflare：运行 `node update-movies.js`
