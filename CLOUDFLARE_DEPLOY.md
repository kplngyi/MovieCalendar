# ☁️ Cloudflare 部署指南

本文档介绍如何将电影播放日程订阅系统部署到 Cloudflare。

## 目录

- [方案 1: Cloudflare Tunnel (推荐，最简单)](#方案-1-cloudflare-tunnel)
- [方案 2: Cloudflare Pages + Workers](#方案-2-cloudflare-pages--workers)
- [方案 3: VPS + Cloudflare CDN](#方案-3-vps--cloudflare-cdn)

---

## 方案 1: Cloudflare Tunnel

**最简单的部署方式，无需修改代码，免费！**

### 前置要求

- Cloudflare 账号（免费）
- 一个域名（可选，可使用 Cloudflare 提供的临时域名）

### 步骤 1：安装 Cloudflared

**macOS:**
```bash
brew install cloudflared
```

**Linux:**
```bash
wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb
sudo dpkg -i cloudflared-linux-amd64.deb
```

**Windows:**
从 [GitHub Releases](https://github.com/cloudflare/cloudflared/releases) 下载安装包

### 步骤 2：登录 Cloudflare

```bash
cloudflared tunnel login
```

这会打开浏览器，选择要使用的域名（或创建新域名）。

### 步骤 3：创建隧道

```bash
# 创建隧道
cloudflared tunnel create movie-calendar

# 记下隧道 ID（显示在输出中）
```

### 步骤 4：配置隧道

创建配置文件 `~/.cloudflared/config.yml`:

```yaml
tunnel: YOUR_TUNNEL_ID
credentials-file: /Users/YOUR_USERNAME/.cloudflared/YOUR_TUNNEL_ID.json

ingress:
  - hostname: movies.your-domain.com  # 替换为你的域名
    service: http://localhost:8000
  - service: http_status:404
```

### 步骤 5：配置 DNS

```bash
cloudflared tunnel route dns YOUR_TUNNEL_ID movies.your-domain.com
```

### 步骤 6：启动服务

**启动应用：**
```bash
cd MovieCalendar
source .venv/bin/activate
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

**启动隧道（新终端）：**
```bash
cloudflared tunnel run movie-calendar
```

### 步骤 7：设置为系统服务（可选）

**macOS/Linux:**
```bash
sudo cloudflared service install
sudo systemctl enable --now cloudflared
```

现在访问 `https://movies.your-domain.com` 即可！

---

## 方案 2: Cloudflare Pages + Workers

将应用重构为无服务器架构。

### 架构说明

- **前端**: 静态 HTML/JS 部署到 Cloudflare Pages
- **后端**: Python FastAPI 改写为 Cloudflare Workers（或使用 Durable Objects）
- **数据**: 使用 Cloudflare KV 或 D1 数据库存储

### 步骤 1：准备静态前端

将 `static/index.html` 修改为直接调用 Workers API：

```javascript
// 修改 API 端点
const API_BASE = '/api';  // Workers 路由

async function loadMovies() {
    const response = await fetch(`${API_BASE}/movies`);
    const data = await response.json();
    // ... 处理数据
}
```

### 步骤 2：创建 Workers 脚本

创建 `workers/index.js`:

```javascript
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    
    // 路由处理
    if (url.pathname === '/api/movies') {
      return handleMovies(env);
    }
    
    if (url.pathname === '/calendar.ics') {
      return handleCalendar(env);
    }
    
    return new Response('Not Found', { status: 404 });
  }
};

async function handleMovies(env) {
  // 从 KV 存储读取电影数据
  const movies = await env.MOVIES_KV.get('movies', { type: 'json' });
  
  return new Response(JSON.stringify({
    total: movies.length,
    movies: movies
  }), {
    headers: { 'Content-Type': 'application/json' }
  });
}

async function handleCalendar(env) {
  // 生成 ICS 日历
  const movies = await env.MOVIES_KV.get('movies', { type: 'json' });
  const ics = generateICS(movies);
  
  return new Response(ics, {
    headers: {
      'Content-Type': 'text/calendar',
      'Content-Disposition': 'attachment; filename="movies.ics"'
    }
  });
}

function generateICS(movies) {
  let ics = 'BEGIN:VCALENDAR\nVERSION:2.0\n';
  
  movies.forEach(movie => {
    ics += `BEGIN:VEVENT\n`;
    ics += `SUMMARY:${movie.title}\n`;
    ics += `DTSTART:${formatDate(movie.start)}\n`;
    ics += `DTEND:${formatDate(movie.end)}\n`;
    ics += `LOCATION:${movie.location || ''}\n`;
    ics += `DESCRIPTION:${movie.note || ''}\n`;
    ics += `END:VEVENT\n`;
  });
  
  ics += 'END:VCALENDAR';
  return ics;
}

function formatDate(dateStr) {
  return dateStr.replace(/[-:]/g, '').split('+')[0] + 'Z';
}
```

### 步骤 3：配置 Wrangler

创建 `wrangler.toml`:

```toml
name = "movie-calendar"
main = "workers/index.js"
compatibility_date = "2024-01-01"

[env.production]
name = "movie-calendar-prod"
route = { pattern = "movies.your-domain.com/*", zone_name = "your-domain.com" }

[[kv_namespaces]]
binding = "MOVIES_KV"
id = "YOUR_KV_NAMESPACE_ID"
```

### 步骤 4：部署

```bash
# 安装 Wrangler
npm install -g wrangler

# 登录
wrangler login

# 创建 KV 命名空间
wrangler kv:namespace create MOVIES_KV

# 上传电影数据
wrangler kv:key put --binding=MOVIES_KV movies "$(cat data/movies.json)"

# 部署 Workers
wrangler deploy

# 部署 Pages
cd static
npx wrangler pages deploy . --project-name movie-calendar
```

---

## 方案 3: VPS + Cloudflare CDN

传统部署 + Cloudflare 加速和防护。

### 步骤 1：在 VPS 上部署

```bash
# SSH 到服务器
ssh user@your-server.com

# 克隆项目
git clone https://github.com/yourusername/MovieCalendar.git
cd MovieCalendar

# 安装依赖
python3 -m venv .venv
source .venv/bin/activate
uv pip install -r requirements.txt

# 创建 systemd 服务
sudo nano /etc/systemd/system/movie-calendar.service
```

服务配置：
```ini
[Unit]
Description=Movie Calendar Service
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory=/var/www/MovieCalendar
Environment="PATH=/var/www/MovieCalendar/.venv/bin"
ExecStart=/var/www/MovieCalendar/.venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000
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

### 步骤 2：配置 Nginx

```nginx
server {
    listen 80;
    server_name movies.your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 步骤 3：配置 Cloudflare

1. 登录 Cloudflare Dashboard
2. 添加网站 `your-domain.com`
3. 更新域名 NS 记录到 Cloudflare
4. 添加 A 记录：`movies` → `your-server-ip`
5. 启用：
   - ✅ 代理状态（橙色云朵）
   - ✅ Always Use HTTPS
   - ✅ Auto Minify (JavaScript, CSS, HTML)
   - ✅ Brotli 压缩
   - ✅ 缓存规则（可选）

### 步骤 4：SSL/TLS 配置

在 Cloudflare Dashboard:
1. SSL/TLS → 选择 "Full (strict)"
2. Edge Certificates → 启用 "Always Use HTTPS"
3. 可选：申请免费的 Origin CA 证书

---

## 🆚 方案对比

| 特性 | Tunnel | Pages + Workers | VPS + CDN |
|------|--------|----------------|-----------|
| **难度** | ⭐ 非常简单 | ⭐⭐⭐ 需要重构 | ⭐⭐ 中等 |
| **成本** | 免费 | 免费（有限额） | VPS 费用 |
| **性能** | 较好 | 最佳（边缘计算） | 好 |
| **灵活性** | 高 | 中 | 最高 |
| **维护** | 低 | 低 | 中 |
| **修改代码** | 不需要 | 需要 | 不需要 |

## 📊 推荐选择

- 🎯 **个人使用/快速部署**: 选择 **Tunnel**
- 🚀 **高流量/全球用户**: 选择 **Pages + Workers**
- 🔧 **完全控制/复杂需求**: 选择 **VPS + CDN**

## 🔒 安全建议

无论使用哪种方案，都建议：

1. ✅ 启用 Cloudflare 的 WAF（Web 应用防火墙）
2. ✅ 配置速率限制防止滥用
3. ✅ 启用 DDoS 防护
4. ✅ 使用强密码和 2FA
5. ✅ 定期更新依赖

## 📝 监控和日志

### Cloudflare Analytics

在 Cloudflare Dashboard 查看：
- 请求数量
- 带宽使用
- 缓存命中率
- 安全事件

### Workers 日志

```bash
wrangler tail
```

### 应用日志

如果使用 Tunnel 或 VPS，查看应用日志：
```bash
# Systemd
sudo journalctl -u movie-calendar -f

# Docker
docker-compose logs -f
```

## 🆘 常见问题

### Q: Tunnel 断开连接怎么办？
**A:** 设置为系统服务会自动重连。手动重启：
```bash
sudo systemctl restart cloudflared
```

### Q: Workers 有请求限制吗？
**A:** 免费版每天 100,000 请求，付费版无限制。

### Q: 如何更新电影数据？
**A:** 
- **Tunnel/VPS**: 直接修改 `data/movies.json`
- **Workers**: 使用 `wrangler kv:key put` 更新 KV 存储

### Q: 可以自定义域名吗？
**A:** 可以！所有方案都支持自定义域名。

## 🎉 完成！

选择适合你的方案，开始部署吧！

需要帮助？查看：
- [Cloudflare 官方文档](https://developers.cloudflare.com/)
- [Wrangler CLI 文档](https://developers.cloudflare.com/workers/wrangler/)
- [项目主文档](README.md)
