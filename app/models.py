"""
数据模型定义
"""
from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Movie(BaseModel):
    """电影日程模型"""
    id: str
    title: str
    start: str  # ISO 8601 format: "2025-01-15T19:00:00+08:00"
    end: str    # ISO 8601 format: "2025-01-15T21:30:00+08:00"
    location: str
    platform: str  # 电视台、影院等
    link: Optional[str] = None  # 订阅/购票链接
    note: Optional[str] = None  # 备注

    class Config:
        json_schema_extra = {
            "example": {
                "id": "movie_001",
                "title": "流浪地球2",
                "start": "2025-01-15T19:00:00+08:00",
                "end": "2025-01-15T21:30:00+08:00",
                "location": "央视电影频道",
                "platform": "CCTV",
                "link": "https://example.com/watch",
                "note": "新春贺岁档"
            }
        }


class MovieResponse(BaseModel):
    """API 响应模型"""
    total: int
    movies: list[Movie]
