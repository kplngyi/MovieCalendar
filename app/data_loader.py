"""
数据加载器 - 从 movies.json 加载电影数据
"""
import json
from pathlib import Path
from typing import List
from app.models import Movie


def load_movies() -> List[Movie]:
    """
    从 movies.json 加载电影数据
    
    Returns:
        Movie 对象列表
    """
    data_file = Path(__file__).parent.parent / "data" / "movies.json"
    
    # 如果文件不存在，返回空列表
    if not data_file.exists():
        return []
    
    try:
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
            movies = [Movie(**item) for item in data.get('movies', [])]
            return movies
    except (json.JSONDecodeError, ValueError) as e:
        print(f"Error loading movies.json: {e}")
        return []


def save_movies(movies: List[Movie]) -> bool:
    """
    保存电影数据到 movies.json
    
    Args:
        movies: 电影列表
        
    Returns:
        是否成功保存
    """
    data_file = Path(__file__).parent.parent / "data" / "movies.json"
    
    try:
        data = {"movies": [movie.model_dump() for movie in movies]}
        with open(data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return True
    except Exception as e:
        print(f"Error saving movies.json: {e}")
        return False
