# 电影播放日程订阅系统

一个完整的电影播放日程管理和日历订阅系统，支持将电影日程发布到系统日历应用（Apple 日历、Google 日历、Outlook等）。

## 功能特性

- 🎬 **电影日程管理**：通过 JSON 文件管理电影播放信息
- 📅 **日历订阅**：生成标准 ICS 格式日历文件，支持系统日历订阅
- 🌐 **Web 界面**：美观的网页展示电影日程，一键订阅
- 🔄 **自动更新**：订阅后自动同步更新
- 🌍 **多语言支持**：完整的 UTF-8 中文支持，不乱码
- 📱 **跨平台**：支持 iOS/macOS 的 Apple 日历、Web 的 Google 日历、Windows 的 Outlook

## 项目结构

```
MovieCalendar/
├── app/                          # 应用代码目录
│   ├── __init__.py              # 包初始化
│   ├── main.py                  # FastAPI 主应用
│   ├── models.py                # 数据模型（Pydantic）
│   ├── data_loader.py           # 数据加载和保存
│   └── ics_generator.py          # ICS 日历生成器
├── data/                         # 数据目录
│   └── movies.json              # 电影数据（JSON 格式）
├── static/                       # 前端静态文件
│   └── index.html               # 主页
├── requirements.txt              # Python 依赖
├── Dockerfile                    # Docker 构建文件
├── docker-compose.yml            # Docker Compose 配置
├── run.sh                        # 本地运行脚本
└── README.md                     # 本项目说明
```

## 快速开始

### 方式 1：本地运行（推荐）

#### 前置要求
- Python 3.8+
- pip 或 conda

#### 安装和运行

```bash
# 1. 进入项目目录
cd MovieCalendar

# 2. 创建虚拟环境（可选但推荐）
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 或
venv\Scripts\activate     # Windows

# 3. 安装依赖
pip install -r requirements.txt

# 4. 启动应用
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# 或直接运行脚本
chmod +x run.sh
./run.sh
```

访问地址：
- 🌐 **首页**：http://localhost:8000
- 📚 **API 文档**：http://localhost:8000/docs
- 📋 **日历文件**：http://localhost:8000/calendar.ics

### 方式 2：Docker 运行

#### 前置要求
- Docker
- Docker Compose

```bash
# 1. 构建并启动容器
docker-compose up -d

# 或手动构建
docker build -t movie-calendar .
docker run -p 8000:8000 -v $(pwd)/data:/app/data movie-calendar
```

## API 文档

### 1. 获取电影列表

**请求**
```
GET /api/movies
```

**响应**
```json
{
  "total": 5,
  "movies": [
    {
      "id": "movie_001",
      "title": "流浪地球2",
      "start": "2025-01-15T19:00:00+08:00",
      "end": "2025-01-15T21:30:00+08:00",
      "location": "央视电影频道",
      "platform": "CCTV",
      "link": "https://example.com/watch",
      "note": "新春贺岁档"
    }
  ]
}
```

### 2. 获取 ICS 日历文件

**请求**
```
GET /calendar.ics
```

**说明**
- 返回标准 ICS 格式的日历文件
- 可直接下载或通过日历应用订阅
- 自动包含所有电影事件信息

## 数据格式

### movies.json 结构

```json
{
  "movies": [
    {
      "id": "movie_001",
      "title": "电影标题",
      "start": "2025-01-15T19:00:00+08:00",
      "end": "2025-01-15T21:30:00+08:00",
      "location": "播放地点",
      "platform": "播放平台",
      "link": "https://example.com/watch",
      "note": "备注信息"
    }
  ]
}
```

**字段说明**
- `id`：唯一标识符（推荐使用 movie_001 格式）
- `title`：电影标题
- `start`：开始时间（ISO 8601 格式，需要包含时区）
- `end`：结束时间（ISO 8601 格式，需要包含时区）
- `location`：播放地点（电视台名称、影院等）
- `platform`：播放平台（CCTV、腾讯视频等）
- `link`：相关链接（可选）
- `note`：备注信息（可选）

## 日历订阅指南

### Apple 日历（iOS/macOS）
1. 打开网页，点击「Apple 日历」按钮
2. 确认订阅即可
3. 日历应用会自动添加此日历

### Google 日历
1. 打开网页，点击「Google 日历」按钮
2. 跳转到 Google 日历页面
3. 粘贴订阅链接并订阅
4. 日程会自动显示在你的日历中

### Outlook
1. 打开网页，点击「Outlook」按钮
2. 跳转到 Outlook 页面
3. 粘贴订阅链接并订阅
4. 日程会自动显示在你的 Outlook 中

### 其他日历应用
1. 点击「复制订阅链接」按钮
2. 在日历应用中选择「订阅日历」或「导入」
3. 粘贴链接或下载 ICS 文件即可

## 部署

### ☁️ Cloudflare Workers + Pages（推荐）

**完全无服务器、全球 CDN、免费额度慷慨**

```bash
# 1. 安装 Wrangler CLI
npm install -g wrangler

# 2. 登录 Cloudflare
wrangler login

# 3. 部署后端（Workers）
./deploy-workers.sh

# 4. 部署前端（Pages）
./deploy-pages.sh
```

详细指南：
- 📖 [完整部署文档](WORKERS_DEPLOY.md)
- ⚡ [快速参考](CLOUDFLARE_QUICKSTART.md)

**优势**：
- ⚡ 极快的全球访问速度
- 🌍 自动全球 CDN 分发
- 💰 免费额度足够个人使用
- 🔒 内置 DDoS 防护
- 📊 实时性能监控

### 🐳 Docker 部署

适合有服务器的用户：

```bash
docker-compose up -d
```

### 🖥️ 传统服务器部署

使用 Uvicorn + Systemd（Linux）

#### 1. 上传代码到服务器
```bash
scp -r MovieCalendar/ user@your-server:/home/user/
```

#### 2. 安装依赖
```bash
cd /home/user/MovieCalendar
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### 3. 创建 Systemd 服务文件
编辑 `/etc/systemd/system/movie-calendar.service`：

```ini
[Unit]
Description=Movie Calendar Service
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/home/user/MovieCalendar
Environment="PATH=/home/user/MovieCalendar/venv/bin"
ExecStart=/home/user/MovieCalendar/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### 4. 启动服务
```bash
sudo systemctl daemon-reload
sudo systemctl enable movie-calendar
sudo systemctl start movie-calendar
sudo systemctl status movie-calendar
```

### 使用 Docker Compose

```bash
# 1. 上传代码到服务器
scp -r MovieCalendar/ user@your-server:/home/user/

# 2. 启动容器
cd /home/user/MovieCalendar
docker-compose up -d

# 3. 查看日志
docker-compose logs -f

# 4. 停止服务
docker-compose down
```

### 使用反向代理（Nginx）

编辑 `/etc/nginx/sites-available/movie-calendar`：

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

启用网站：
```bash
sudo ln -s /etc/nginx/sites-available/movie-calendar /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

### 支持 HTTPS（使用 Let's Encrypt）

```bash
sudo certbot certonly --standalone -d your-domain.com
sudo certbot install --nginx -d your-domain.com
```

修改后的 Nginx 配置会自动包含 HTTPS。

## 更新电影数据

### 方法 1：直接编辑 JSON 文件

编辑 `data/movies.json`，按照格式添加或修改电影信息：

```json
{
  "movies": [
    {
      "id": "movie_006",
      "title": "新电影标题",
      "start": "2025-03-01T19:00:00+08:00",
      "end": "2025-03-01T21:00:00+08:00",
      "location": "影视平台",
      "platform": "streaming",
      "link": "https://example.com/new-movie",
      "note": "最新上映"
    }
  ]
}
```

修改后，应用会自动加载最新数据。

## 常见问题

### Q: 如何更改订阅链接？
A: 如果域名变更，只需更改网页中的 `baseUrl` 即可。日历应用会自动同步。

### Q: 支持多个日历吗？
A: 目前支持单个日历。如需多个日历，可创建多个实例，分别监听不同端口。

### Q: 如何处理时区问题？
A: 所有时间使用 ISO 8601 格式（包含时区信息），自动处理跨时区问题。

### Q: 可以添加提前提醒吗？
A: 可以。编辑 ICS 生成器，添加 VALARM 组件即可。

### Q: 支持导出为其他格式吗？
A: 目前仅支持 ICS 格式。如需其他格式，可扩展 `ics_generator.py`。

## 技术栈

- **后端框架**：FastAPI
- **服务器**：Uvicorn
- **数据库**：JSON 文件（轻量级）
- **前端**：HTML5 + CSS3 + Vanilla JavaScript
- **容器化**：Docker + Docker Compose
- **日历格式**：iCalendar (RFC 5545)

## 许可证

MIT License

## 支持和反馈

如有问题，请通过以下方式反馈：
- 提交 Issue
- 发送邮件给项目维护者

## 更新日志

### v1.0.0 (2025-01-01)
- ✅ 核心功能完成
- ✅ Web 界面实现
- ✅ Docker 支持
- ✅ 文档编写

---

**开发者友好的提示**：本项目代码简洁易懂，欢迎扩展和定制！
