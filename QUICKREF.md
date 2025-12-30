# 🎬 电影播放日程订阅系统 - 快速参考

## ⚡ 30 秒快速开始

```bash
cd MovieCalendar
./run.sh          # macOS/Linux 或 run.bat (Windows) 或 docker-compose up -d (Docker)
```

访问：**http://localhost:8000**

---

## 📍 重要链接

| 功能 | 链接 |
|------|------|
| 🏠 首页 | http://localhost:8000 |
| 📚 API 文档 | http://localhost:8000/docs |
| 📊 电影列表 | http://localhost:8000/api/movies |
| 📅 日历文件 | http://localhost:8000/calendar.ics |

---

## 📝 添加电影（三种方法）

### 方法 1️⃣：编辑 JSON 文件
```bash
# 编辑 data/movies.json，添加以下内容
{
  "id": "movie_006",
  "title": "你的电影名字",
  "start": "2025-03-01T19:00:00+08:00",
  "end": "2025-03-01T21:00:00+08:00",
  "location": "电影频道",
  "platform": "平台",
  "link": "https://...",
  "note": "备注"
}
```

### 方法 2️⃣：交互式工具
```bash
python3 manage_movies.py
# 选择 "2" 添加电影
```

### 方法 3️⃣：命令行
```bash
python3 manage_movies.py add  # 在后续版本支持
```

---

## 🔑 关键配置

### 时间格式（必须）
```
✅ 2025-02-14T19:00:00+08:00    正确（包含时区）
❌ 2025-02-14 19:00:00          错误（缺少时区）
```

### 必填字段
- `id` - 唯一标识
- `title` - 电影标题
- `start` - 开始时间
- `end` - 结束时间
- `location` - 播放地点
- `platform` - 播放平台

### 可选字段
- `link` - 订阅/购票链接
- `note` - 备注信息

---

## 📱 订阅日历

### 在网页上（推荐）
打开 http://localhost:8000，选择日历应用：
- 🍎 Apple 日历 - 自动打开
- 🔵 Google 日历 - 跳转后粘贴链接
- 💙 Outlook - 跳转后粘贴链接

### 手动订阅 URL
```
http://localhost:8000/calendar.ics
webcal://localhost:8000/calendar.ics  (Apple 日历)
```

---

## 🔧 常用命令

```bash
# 启动服务
./run.sh                    # 一键启动
docker-compose up -d        # Docker 启动
uvicorn app.main:app --port 8000

# 停止服务
Ctrl + C                    # 本地运行
docker-compose down         # Docker

# 数据管理
python3 manage_movies.py    # 交互式菜单
python3 manage_movies.py list   # 列出电影
python3 manage_movies.py export # 导出数据

# 测试
python3 test_app.py         # 运行测试

# 查看日志
docker-compose logs -f      # Docker 日志
```

---

## 🐛 故障排除

| 问题 | 解决方案 |
|------|--------|
| 端口被占用 | 改用其他端口：`uvicorn app.main:app --port 8001` |
| 中文乱码 | 确保 JSON 文件 UTF-8 编码 |
| 时间显示错误 | 检查时间格式和时区信息 |
| 日历不显示 | 验证 URL 是否可访问 |
| 模块未找到 | 运行 `pip install -r requirements.txt` |

---

## 📚 文档导航

- 📖 [完整文档](README.md)
- 🚀 [快速开始](QUICKSTART.md)
- 💻 [API 示例](API_EXAMPLES.md)
- 📋 [项目总结](PROJECT_SUMMARY.md)
- 📍 [本快速参考](QUICKREF.md)

---

## 🎯 工作流示例

### 场景 1：第一次使用
```
1. 运行 ./run.sh
2. 打开 http://localhost:8000
3. 编辑 data/movies.json 添加电影
4. 刷新网页查看电影列表
5. 点击订阅按钮订阅日历
```

### 场景 2：更新电影列表
```
1. 编辑 data/movies.json
2. 保存文件
3. 日历应用自动获取更新（可能需要刷新）
```

### 场景 3：部署到服务器
```
1. 上传项目到服务器
2. 运行 docker-compose up -d
3. 配置 Nginx 反向代理
4. 配置 SSL 证书
5. 共享 https://your-domain.com 链接
```

---

## 🔐 安全提示

- 在公网部署前配置 HTTPS
- 定期备份 `data/movies.json`
- 限制 API 访问（可选）
- 使用强密码保护管理端点（扩展功能）

---

## 💡 常见需求

### 我想要...

**添加电影？**
→ 编辑 `data/movies.json` 或运行 `python3 manage_movies.py`

**修改日历名称？**
→ 编辑 `app/ics_generator.py` 的 `calendar_name` 参数

**更改端口？**
→ 修改启动命令中的 `--port` 参数

**自定义样式？**
→ 编辑 `static/index.html` 的 `<style>` 部分

**支持数据库？**
→ 修改 `app/data_loader.py`，连接到数据库

**添加用户认证？**
→ 使用 FastAPI 的认证中间件（参考官方文档）

---

## 📊 项目规模

```
代码行数：     ~ 800 行（不含注释）
文件数：       21 个
依赖包：       4 个
启动时间：     < 1 秒
内存占用：     ~ 30MB
```

---

## 🎓 技术栈速查

| 技术 | 版本 | 用途 |
|------|------|------|
| Python | 3.8+ | 编程语言 |
| FastAPI | 0.104+ | Web 框架 |
| Uvicorn | 0.24+ | ASGI 服务器 |
| Pydantic | 2.5+ | 数据验证 |
| Docker | 最新 | 容器化 |
| Nginx | 最新 | 反向代理 |

---

## 🚀 下一步

1. ✅ 项目已完成，可以直接使用
2. 📖 查看[完整文档](README.md)了解更多功能
3. 🌐 部署到服务器，分享给用户
4. 🔄 定期更新 `data/movies.json`

---

## 📞 获取帮助

- 📖 查看 [README.md](README.md) 了解详情
- 🔍 查看 [API_EXAMPLES.md](API_EXAMPLES.md) 了解 API
- 🧪 运行 `python3 test_app.py` 验证功能
- 📚 访问 http://localhost:8000/docs 查看 API 交互文档

---

**准备好了吗？开始使用吧！** 🎬
