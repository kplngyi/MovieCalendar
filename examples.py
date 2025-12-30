"""
示例：如何添加测试数据
"""

from app.data_loader import save_movies
from app.models import Movie

# 创建示例电影数据
example_movies = [
    Movie(
        id="movie_001",
        title="流浪地球2",
        start="2025-01-15T19:00:00+08:00",
        end="2025-01-15T21:30:00+08:00",
        location="央视电影频道",
        platform="CCTV",
        link="https://example.com/watch/movie_001",
        note="新春贺岁档大片"
    ),
    Movie(
        id="movie_002",
        title="长津湖",
        start="2025-01-22T20:00:00+08:00",
        end="2025-01-22T22:45:00+08:00",
        location="腾讯视频",
        platform="streaming",
        link="https://example.com/watch/movie_002",
        note="战争史诗巨作"
    ),
]

# 保存到 data/movies.json
if save_movies(example_movies):
    print("✅ 测试数据已保存到 data/movies.json")
else:
    print("❌ 保存失败")
