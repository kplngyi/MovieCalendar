"""
ICS 日历生成器
根据 movies.json 生成标准 ICS 格式的日历文件
"""
from datetime import datetime
from typing import List
from urllib.parse import quote
from app.models import Movie


def generate_ics(movies: List[Movie], calendar_name: str = "电影播放日程") -> str:
    """
    生成 ICS 格式的日历内容
    
    Args:
        movies: 电影列表
        calendar_name: 日历名称
        
    Returns:
        ICS 格式的字符串内容
    """
    
    # ICS 文件头
    ics_lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Movie Calendar//MovieCalendar 1.0//CN",
        f"CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{calendar_name}",
        f"X-WR-TIMEZONE:Asia/Shanghai",
        f"X-WR-CALDESC:电影播放日程订阅",
        "BEGIN:VTIMEZONE",
        "TZID:Asia/Shanghai",
        "BEGIN:STANDARD",
        "DTSTART:19700101T000000",
        "TZOFFSETFROM:+0800",
        "TZOFFSETTO:+0800",
        "TZNAME:CST",
        "END:STANDARD",
        "END:VTIMEZONE",
    ]
    
    # 添加事件
    for movie in movies:
        ics_lines.extend(_create_vevent(movie))
    
    # ICS 文件尾
    ics_lines.append("END:VCALENDAR")
    
    return "\r\n".join(ics_lines)


def _create_vevent(movie: Movie) -> List[str]:
    """
    创建单个 VEVENT 条目
    """
    # 解析时间戳（支持 ISO 8601 格式）
    try:
        start_dt = datetime.fromisoformat(movie.start.replace('Z', '+00:00'))
        end_dt = datetime.fromisoformat(movie.end.replace('Z', '+00:00'))
    except ValueError:
        # 如果解析失败，返回空列表
        return []
    
    # 转换为 UTC 时间，然后格式化为 ICS 需要的格式（YYYYMMDDTHHMMSSZ）
    start_utc = start_dt.astimezone().strftime('%Y%m%dT%H%M%S')
    end_utc = end_dt.astimezone().strftime('%Y%m%dT%H%M%S')
    
    # 生成时间戳（当前时间，用于DTSTAMP）
    now = datetime.now().astimezone().strftime('%Y%m%dT%H%M%S')
    
    # 构建描述
    description = ""
    if movie.note:
        description += f"备注: {movie.note}\\n"
    if movie.link:
        description += f"链接: {movie.link}\\n"
    if movie.platform:
        description += f"平台: {movie.platform}"
    
    # 构建 VEVENT
    lines = [
        "BEGIN:VEVENT",
        f"DTSTART:{start_utc}",
        f"DTEND:{end_utc}",
        f"DTSTAMP:{now}",
        f"UID:{movie.id}@moviecalendar.local",
        f"CREATED:{now}",
        f"LAST-MODIFIED:{now}",
        f"SUMMARY:🎬 {movie.title}",
        f"LOCATION:{movie.location}",
    ]
    
    # 添加描述（如果有内容）
    if description:
        # ICS 格式要求描述字段中的特殊字符需要转义
        description_escaped = description.replace("\\", "\\\\").replace("\n", "\\n")
        lines.append(f"DESCRIPTION:{description_escaped}")
    
    # 添加链接作为 URL 属性（如果有）
    if movie.link:
        lines.append(f"URL:{movie.link}")
    
    # 确保中文不乱码，使用 CHARSET=UTF-8
    lines.append("TRANSP:OPAQUE")
    lines.append("STATUS:CONFIRMED")
    lines.append("SEQUENCE:0")
    lines.append("END:VEVENT")
    
    return lines
