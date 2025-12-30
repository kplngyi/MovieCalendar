#!/usr/bin/env python3
"""
电影数据管理脚本
用于快速添加、删除或更新电影信息
"""

import json
import sys
from pathlib import Path
from datetime import datetime, timedelta
from app.models import Movie
from app.data_loader import load_movies, save_movies


def list_movies():
    """列出所有电影"""
    movies = load_movies()
    if not movies:
        print("📭 暂无电影")
        return
    
    print(f"\n📽️  共有 {len(movies)} 部电影:\n")
    for i, movie in enumerate(movies, 1):
        print(f"{i}. 🎬 {movie.title}")
        print(f"   ID: {movie.id}")
        print(f"   ⏰ {movie.start} ~ {movie.end}")
        print(f"   📍 {movie.location} ({movie.platform})")
        if movie.note:
            print(f"   📝 {movie.note}")
        print()


def add_movie():
    """交互式添加电影"""
    print("\n➕ 添加新电影\n")
    
    try:
        movie_id = input("ID (例: movie_001): ").strip()
        if not movie_id:
            print("❌ ID 不能为空")
            return
        
        title = input("标题: ").strip()
        if not title:
            print("❌ 标题不能为空")
            return
        
        start = input("开始时间 (ISO 8601, 例: 2025-01-15T19:00:00+08:00): ").strip()
        if not start:
            print("❌ 开始时间不能为空")
            return
        
        end = input("结束时间 (ISO 8601, 例: 2025-01-15T21:30:00+08:00): ").strip()
        if not end:
            print("❌ 结束时间不能为空")
            return
        
        location = input("地点: ").strip()
        if not location:
            print("❌ 地点不能为空")
            return
        
        platform = input("平台 (例: CCTV, 腾讯视频): ").strip()
        if not platform:
            print("❌ 平台不能为空")
            return
        
        link = input("链接 (可选, 按 Enter 跳过): ").strip()
        note = input("备注 (可选, 按 Enter 跳过): ").strip()
        
        # 创建 Movie 对象
        movie = Movie(
            id=movie_id,
            title=title,
            start=start,
            end=end,
            location=location,
            platform=platform,
            link=link if link else None,
            note=note if note else None
        )
        
        # 加载现有电影
        movies = load_movies()
        
        # 检查 ID 是否已存在
        if any(m.id == movie_id for m in movies):
            print(f"⚠️  ID '{movie_id}' 已存在，是否覆盖? (y/n)")
            if input().lower() != 'y':
                print("❌ 已取消")
                return
            movies = [m for m in movies if m.id != movie_id]
        
        # 添加电影
        movies.append(movie)
        
        # 保存
        if save_movies(movies):
            print(f"✅ 电影 '{title}' 添加成功！")
        else:
            print("❌ 保存失败")
    
    except Exception as e:
        print(f"❌ 错误: {e}")


def remove_movie():
    """删除电影"""
    movies = load_movies()
    if not movies:
        print("📭 暂无电影")
        return
    
    list_movies()
    
    try:
        movie_id = input("输入要删除的电影 ID: ").strip()
        
        original_count = len(movies)
        movies = [m for m in movies if m.id != movie_id]
        
        if len(movies) == original_count:
            print(f"❌ 未找到 ID '{movie_id}' 的电影")
            return
        
        if save_movies(movies):
            print(f"✅ 电影已删除！")
        else:
            print("❌ 保存失败")
    
    except Exception as e:
        print(f"❌ 错误: {e}")


def clear_movies():
    """清空所有电影"""
    print("⚠️  确定要清空所有电影吗? (y/n)")
    if input().lower() != 'y':
        print("❌ 已取消")
        return
    
    if save_movies([]):
        print("✅ 所有电影已清空")
    else:
        print("❌ 保存失败")


def export_movies():
    """导出电影数据为 JSON"""
    movies = load_movies()
    print(json.dumps(
        {"movies": [m.model_dump() for m in movies]},
        ensure_ascii=False,
        indent=2
    ))


def import_movies(file_path):
    """导入电影数据"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            movies = [Movie(**item) for item in data.get('movies', [])]
        
        if save_movies(movies):
            print(f"✅ 成功导入 {len(movies)} 部电影")
        else:
            print("❌ 保存失败")
    
    except Exception as e:
        print(f"❌ 错误: {e}")


def main():
    """主菜单"""
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == 'list':
            list_movies()
        elif command == 'add':
            add_movie()
        elif command == 'remove':
            remove_movie()
        elif command == 'clear':
            clear_movies()
        elif command == 'export':
            export_movies()
        elif command == 'import' and len(sys.argv) > 2:
            import_movies(sys.argv[2])
        else:
            print_help()
    else:
        print_menu()


def print_menu():
    """打印交互菜单"""
    while True:
        print("\n🎬 电影数据管理工具\n")
        print("1. 📋 列出所有电影")
        print("2. ➕ 添加电影")
        print("3. ❌ 删除电影")
        print("4. 🗑️  清空所有电影")
        print("5. 📤 导出数据")
        print("6. 📥 导入数据")
        print("0. 退出\n")
        
        choice = input("请选择 (0-6): ").strip()
        
        if choice == '0':
            print("👋 再见!")
            break
        elif choice == '1':
            list_movies()
        elif choice == '2':
            add_movie()
        elif choice == '3':
            remove_movie()
        elif choice == '4':
            clear_movies()
        elif choice == '5':
            export_movies()
        elif choice == '6':
            file_path = input("输入导入文件路径: ").strip()
            import_movies(file_path)
        else:
            print("❌ 无效选择")


def print_help():
    """打印帮助信息"""
    print("""
电影数据管理工具

用法:
  python manage_movies.py list          - 列出所有电影
  python manage_movies.py add           - 添加电影（交互式）
  python manage_movies.py remove        - 删除电影（交互式）
  python manage_movies.py clear         - 清空所有电影
  python manage_movies.py export        - 导出数据为 JSON
  python manage_movies.py import <文件> - 导入数据
  python manage_movies.py               - 进入交互菜单
    """)


if __name__ == '__main__':
    main()
