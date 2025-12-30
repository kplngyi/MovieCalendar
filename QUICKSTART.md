# 🚀 快速开始指南

欢迎使用**电影播放日程订阅系统**！按照本指南快速启动服务。

## 📋 目录结构

```
MovieCalendar/
├── app/                          # 应用核心代码
│   ├── main.py                  # FastAPI 应用入口
│   ├── models.py                # 数据模型定义
│   ├── data_loader.py           # JSON 数据加载
│   ├── ics_generator.py         # ICS 日历生成
│   └── __init__.py
├── data/                         # 数据目录
│   └── movies.json              # 电影数据源
├── static/                       # 前端网页
│   └── index.html               # 主页（支持日历订阅）
├── requirements.txt              # Python 依赖列表
├── run.sh                        # macOS/Linux 启动脚本
├── run.bat                       # Windows 启动脚本
├── manage_movies.py              # 电影数据管理工具
├── test_app.py                  # 单元测试
├── Dockerfile                    # Docker 镜像配置
├── docker-compose.yml            # Docker Compose 配置
├── examples.py                  # 使用示例
└── README.md                     # 完整文档
```

## ⚡ 最快启动（3 步）

### 方法 1️⃣：一键启动（推荐）

**macOS/Linux：**
```bash
cd MovieCalendar
chmod +x run.sh
./run.sh
```

**Windows：**
```cmd
cd MovieCalendar
run.bat
```

**Docker：**
```bash
cd MovieCalendar
docker-compose up -d
```

### 方法 2️⃣：手动启动

```bash
# 1. 进入目录
cd MovieCalendar

# 2. 创建虚拟环境并安装依赖
python3 -m venv venv
source venv/bin/activate  # macOS/Linux 或 venv\Scripts\activate (Windows)
pip install -r requirements.txt

# 3. 启动服务
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## 🌐 访问应用

启动成功后，访问以下地址：

| 功能 | 地址 |
|------|------|
| 🏠 主页 | http://localhost:8000 |
| 📚 API 文档 | http://localhost:8000/docs |
| 📊 电影列表 API | http://localhost:8000/api/movies |
| 📅 日历文件 | http://localhost:8000/calendar.ics |

## 📝 添加电影

### 方法 1：编辑 JSON 文件

编辑 `data/movies.json`，参考格式：

```json
{
  "movies": [
    {
      "id": "movie_001",
      "title": "你的电影名字",
      "start": "2025-02-14T19:00:00+08:00",
      "end": "2025-02-14T21:30:00+08:00",
      "location": "播放地点",
      "platform": "平台名",
      "link": "https://...",
      "note": "备注"
    }
  ]
}
```

### 方法 2：交互式管理工具

```bash
# 激活虚拟环境后
python3 manage_movies.py
```

菜单选项：
- `1` - 列出所有电影
- `2` - 添加电影
- `3` - 删除电影
- `4` - 清空所有电影
- `5` - 导出为 JSON
- `6` - 导入 JSON 数据

### 方法 3：命令行管理

```bash
# 列表
python3 manage_movies.py list

# 导出
python3 manage_movies.py export > backup.json

# 导入
python3 manage_movies.py import backup.json
```

## 📱 订阅日历

打开 http://localhost:8000，点击对应日历应用：

### 🍎 Apple 日历（iOS/macOS）
1. 点击「Apple 日历」按钮
2. 自动打开日历应用
3. 确认订阅

### 🔵 Google 日历
1. 点击「Google 日历」按钮
2. 跳转至 Google 日历
3. 粘贴链接订阅

### 💙 Outlook
1. 点击「Outlook」按钮
2. 跳转至 Outlook
3. 粘贴链接订阅

### 其他应用
1. 点击「复制订阅链接」
2. 在日历应用中选择「订阅」
3. 粘贴链接

## 🔧 运行测试

验证所有功能是否正常：

```bash
# 激活虚拟环境后
python3 test_app.py
```

输出示例：
```
==================================================
🧪 电影播放日程订阅系统 - 测试套件
==================================================

✅ 测试数据模型...
  ✓ Movie 模型验证通过
  ✓ MovieResponse 模型验证通过
  
✅ 测试 ICS 生成...
  ✓ ICS 格式验证通过
  
... (更多测试)

✅ 所有测试通过！
```

## 🌍 部署到服务器

### 使用 Systemd（推荐）

编辑 `/etc/systemd/system/movie-calendar.service`：

```ini
[Unit]
Description=Movie Calendar Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/MovieCalendar
Environment="PATH=/var/www/MovieCalendar/venv/bin"
ExecStart=/var/www/MovieCalendar/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always

[Install]
WantedBy=multi-user.target
```

启动服务：
```bash
sudo systemctl daemon-reload
sudo systemctl enable movie-calendar
sudo systemctl start movie-calendar
```

### 使用 Docker

```bash
docker-compose up -d

# 查看日志
docker-compose logs -f

# 停止
docker-compose down
```

### 配置 Nginx 反向代理

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

启用：
```bash
sudo ln -s /etc/nginx/sites-available/movie-calendar /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
```

## 🆘 常见问题

### Q: 启动失败，显示「地址已被使用」
**A:** 换个端口
```bash
uvicorn app.main:app --port 8001
```

### Q: 时间总是不对
**A:** 检查 `start` 和 `end` 字段的格式。必须是 ISO 8601 格式，如：
```
2025-02-14T19:00:00+08:00  ✓ 正确
2025-02-14T19:00:00        ✗ 缺少时区
```

### Q: 中文显示乱码
**A:** 确保 JSON 文件使用 UTF-8 编码（几乎所有编辑器都支持）

### Q: 日历订阅不工作
**A:** 检查 URL 是否可访问。如果在本地网络，需要配置域名或使用 IP 地址。

### Q: 如何修改端口
**A:** 修改启动命令中的 `--port` 参数，或编辑 `docker-compose.yml`

## 📞 支持

- 📖 完整文档：[README.md](README.md)
- 📚 API 文档：http://localhost:8000/docs
- 🐛 报告问题：检查日志或测试输出

## 🎉 完成！

现在你有了一个完整的电影播放日程订阅系统！

- ✅ 网页展示
- ✅ 日历订阅
- ✅ 自动更新
- ✅ 中文支持

祝你使用愉快！🎬
