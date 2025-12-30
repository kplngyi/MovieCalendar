# 📚 API 使用示例

## 目录

1. [获取电影列表](#获取电影列表)
2. [下载日历文件](#下载日历文件)
3. [日历订阅 URL](#日历订阅-url)
4. [编程集成](#编程集成)
5. [错误处理](#错误处理)

---

## 获取电影列表

### 请求

```bash
curl -X GET "http://localhost:8000/api/movies"
```

或使用 Python：

```python
import requests

response = requests.get("http://localhost:8000/api/movies")
data = response.json()

print(f"共有 {data['total']} 部电影")
for movie in data['movies']:
    print(f"- {movie['title']} ({movie['platform']})")
```

### 响应示例

```json
{
  "total": 2,
  "movies": [
    {
      "id": "movie_001",
      "title": "保存测试",
      "start": "2025-03-01T10:00:00+08:00",
      "end": "2025-03-01T12:00:00+08:00",
      "location": "测试",
      "platform": "测试",
      "link": null,
      "note": "保存测试备注"
    },
    {
      "id": "movie_002",
      "title": "另一部电影",
      "start": "2025-03-02T14:00:00+08:00",
      "end": "2025-03-02T16:00:00+08:00",
      "location": "测试位置2",
      "platform": "测试平台2",
      "link": null,
      "note": null
    }
  ]
}
```

### 响应字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| `total` | integer | 电影总数 |
| `movies` | array | 电影列表 |
| `id` | string | 唯一标识 |
| `title` | string | 电影标题 |
| `start` | string | 开始时间（ISO 8601） |
| `end` | string | 结束时间（ISO 8601） |
| `location` | string | 播放地点 |
| `platform` | string | 播放平台 |
| `link` | string/null | 相关链接 |
| `note` | string/null | 备注信息 |

---

## 下载日历文件

### 请求

```bash
# 直接下载 ICS 文件
curl -X GET "http://localhost:8000/calendar.ics" -o movies.ics
```

或在浏览器中访问：
```
http://localhost:8000/calendar.ics
```

### 响应

返回标准 ICS 格式的日历文件，可以：
- 📥 直接下载
- 📱 导入到日历应用
- 📅 订阅到系统日历

### ICS 文件示例

```
BEGIN:VCALENDAR
VERSION:2.0
PRODID:-//Movie Calendar//MovieCalendar 1.0//CN
CALSCALE:GREGORIAN
METHOD:PUBLISH
X-WR-CALNAME:电影播放日程
X-WR-TIMEZONE:Asia/Shanghai
X-WR-CALDESC:电影播放日程订阅
BEGIN:VTIMEZONE
TZID:Asia/Shanghai
...
BEGIN:VEVENT
DTSTART:20250301T100000
DTEND:20250301T120000
UID:movie_001@moviecalendar.local
SUMMARY:🎬 保存测试
LOCATION:测试
DESCRIPTION:备注: 保存测试备注
...
END:VEVENT
...
END:VCALENDAR
```

---

## 日历订阅 URL

### 标准 HTTP URL

```
http://your-domain.com/calendar.ics
```

用于 Google 日历、Outlook 等 Web 应用

### WebCal 协议 URL

```
webcal://your-domain.com/calendar.ics
```

用于 Apple 日历、iOS 日历等应用

### 使用示例

#### Apple 日历（macOS）

```bash
# 命令行订阅
open "webcal://your-domain.com/calendar.ics"
```

#### Google 日历

1. 访问 https://calendar.google.com
2. 点击「设置」→「添加日历」→「订阅日历」
3. 粘贴 URL：`http://your-domain.com/calendar.ics`

#### Outlook

1. 访问 https://outlook.com
2. 点击「添加日历」→「从 Internet」
3. 粘贴 URL：`http://your-domain.com/calendar.ics`

---

## 编程集成

### Python 集成

```python
import requests
from icalendar import Calendar
from datetime import datetime

# 获取电影列表
def get_movies(api_url="http://localhost:8000"):
    response = requests.get(f"{api_url}/api/movies")
    return response.json()

# 下载日历
def download_calendar(api_url="http://localhost:8000", save_path="movies.ics"):
    response = requests.get(f"{api_url}/calendar.ics")
    with open(save_path, 'wb') as f:
        f.write(response.content)
    return save_path

# 解析日历
def parse_calendar(ics_url="http://localhost:8000/calendar.ics"):
    response = requests.get(ics_url)
    cal = Calendar.from_ical(response.content)
    
    for component in cal.walk():
        if component.name == "VEVENT":
            print(f"事件: {component.get('summary')}")
            print(f"时间: {component.get('dtstart').dt} - {component.get('dtend').dt}")
            print()

# 示例
if __name__ == "__main__":
    movies = get_movies()
    print(f"获取到 {movies['total']} 部电影")
    
    download_calendar()
    print("日历已下载")
    
    parse_calendar()
```

### JavaScript 集成

```javascript
// 获取电影列表
async function getMovies(apiUrl = "http://localhost:8000") {
    const response = await fetch(`${apiUrl}/api/movies`);
    return await response.json();
}

// 显示电影列表
async function displayMovies() {
    const data = await getMovies();
    
    console.log(`共有 ${data.total} 部电影:`);
    data.movies.forEach(movie => {
        console.log(`- ${movie.title} (${movie.platform})`);
        console.log(`  时间: ${movie.start} ~ ${movie.end}`);
        console.log(`  地点: ${movie.location}`);
        if (movie.note) {
            console.log(`  备注: ${movie.note}`);
        }
        console.log();
    });
}

// 订阅日历
function subscribeCalendar() {
    const calendarUrl = "http://localhost:8000/calendar.ics";
    
    // 复制到剪贴板
    navigator.clipboard.writeText(calendarUrl);
    alert("日历订阅链接已复制!");
    
    // 或直接下载
    window.open(calendarUrl);
}

// 示例
displayMovies();
```

### cURL 示例

```bash
# 1. 获取电影列表
curl -X GET "http://localhost:8000/api/movies" \
  -H "accept: application/json"

# 2. 下载日历文件
curl -X GET "http://localhost:8000/calendar.ics" \
  -H "accept: text/calendar" \
  -o movies.ics

# 3. 获取 API 文档
curl -X GET "http://localhost:8000/docs"

# 4. 健康检查
curl -X GET "http://localhost:8000/health"
```

---

## 错误处理

### 可能的错误

#### 404 Not Found

```json
{
  "detail": "Not Found"
}
```

**原因**：端点不存在
**解决**：检查 URL 是否正确

#### 500 Internal Server Error

```json
{
  "detail": "加载电影数据失败: ..."
}
```

**原因**：数据加载或处理失败
**解决**：检查 `data/movies.json` 文件是否存在和格式是否正确

#### 时间解析错误

如果电影时间显示不正确，检查：
1. ✅ 使用 ISO 8601 格式：`2025-02-14T19:00:00+08:00`
2. ✅ 包含时区信息：`+08:00`
3. ✅ 日期在合理范围内

---

## 最佳实践

### 1. 缓存考虑

```python
import requests
from functools import lru_cache
import time

@lru_cache(maxsize=1)
def get_movies_cached(cache_time=300):
    """带缓存的电影列表获取（5分钟更新一次）"""
    response = requests.get("http://localhost:8000/api/movies")
    return response.json()
```

### 2. 错误重试

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def requests_with_retry(retries=3, backoff_factor=0.3):
    """创建带重试机制的 requests session"""
    session = requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session

# 使用
session = requests_with_retry()
response = session.get("http://localhost:8000/api/movies")
```

### 3. 时间处理

```python
from datetime import datetime, timezone

def parse_iso_datetime(iso_string):
    """解析 ISO 8601 日期时间"""
    dt = datetime.fromisoformat(iso_string.replace('Z', '+00:00'))
    return dt

# 示例
start_time = parse_iso_datetime("2025-02-14T19:00:00+08:00")
print(f"开始时间: {start_time}")
print(f"本地时间: {start_time.astimezone()}")
```

---

## 测试 API

访问 FastAPI 自动生成的文档：

```
http://localhost:8000/docs
```

在 Swagger UI 中可以直接测试所有 API 端点。

---

## 更多帮助

- 📖 [完整文档](README.md)
- 🚀 [快速开始](QUICKSTART.md)
- 🔧 [项目配置](README.md#部署到服务器)
