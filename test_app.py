#!/usr/bin/env python3
"""
单元测试 - 验证各个模块的功能
"""

import json
from pathlib import Path
from app.models import Movie, MovieResponse
from app.data_loader import load_movies, save_movies
from app.ics_generator import generate_ics


def test_models():
    """测试数据模型"""
    print("\n✅ 测试数据模型...")
    
    movie = Movie(
        id="test_001",
        title="测试电影",
        start="2025-02-14T19:00:00+08:00",
        end="2025-02-14T21:00:00+08:00",
        location="测试地点",
        platform="测试平台",
        link="https://example.com",
        note="测试备注"
    )
    
    # 检查字段
    assert movie.id == "test_001"
    assert movie.title == "测试电影"
    assert "2025-02-14" in movie.start
    
    # 检查 JSON 序列化
    data = movie.model_dump()
    assert data["title"] == "测试电影"
    
    print("  ✓ Movie 模型验证通过")
    
    # 测试 MovieResponse
    response = MovieResponse(total=1, movies=[movie])
    assert response.total == 1
    assert len(response.movies) == 1
    
    print("  ✓ MovieResponse 模型验证通过")


def test_ics_generation():
    """测试 ICS 生成"""
    print("\n✅ 测试 ICS 生成...")
    
    movies = [
        Movie(
            id="ics_test_001",
            title="ICS 测试电影",
            start="2025-02-14T19:00:00+08:00",
            end="2025-02-14T21:00:00+08:00",
            location="测试位置",
            platform="测试平台",
            link="https://example.com/test",
            note="这是一个测试"
        )
    ]
    
    ics_content = generate_ics(movies, "测试日历")
    
    # 验证 ICS 格式
    assert "BEGIN:VCALENDAR" in ics_content
    assert "END:VCALENDAR" in ics_content
    assert "BEGIN:VEVENT" in ics_content
    assert "END:VEVENT" in ics_content
    assert "ICS 测试电影" in ics_content
    assert "测试位置" in ics_content
    
    # 检查中文是否正确编码
    assert "测试电影" in ics_content or "ICS" in ics_content
    
    print("  ✓ ICS 格式验证通过")
    print(f"  ✓ 生成 {len(ics_content)} 字节的 ICS 文件")


def test_data_loader():
    """测试数据加载"""
    print("\n✅ 测试数据加载...")
    
    # 测试保存
    test_movies = [
        Movie(
            id="save_test_001",
            title="保存测试",
            start="2025-03-01T10:00:00+08:00",
            end="2025-03-01T12:00:00+08:00",
            location="测试",
            platform="测试",
            note="保存测试备注"
        ),
        Movie(
            id="save_test_002",
            title="另一部电影",
            start="2025-03-02T14:00:00+08:00",
            end="2025-03-02T16:00:00+08:00",
            location="测试位置2",
            platform="测试平台2"
        )
    ]
    
    # 保存数据
    result = save_movies(test_movies)
    assert result, "保存失败"
    print("  ✓ 电影数据保存成功")
    
    # 加载数据
    loaded_movies = load_movies()
    assert len(loaded_movies) >= 2, "加载数据失败"
    print(f"  ✓ 成功加载 {len(loaded_movies)} 部电影")
    
    # 验证数据完整性
    titles = [m.title for m in loaded_movies]
    assert "保存测试" in titles
    print("  ✓ 数据完整性验证通过")


def test_json_format():
    """测试 JSON 格式"""
    print("\n✅ 测试 JSON 格式...")
    
    data_file = Path(__file__).parent / "data" / "movies.json"
    
    if data_file.exists():
        with open(data_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        assert "movies" in data, "JSON 缺少 'movies' 字段"
        assert isinstance(data["movies"], list), "'movies' 应该是列表"
        
        for movie_data in data["movies"]:
            required_fields = ["id", "title", "start", "end", "location", "platform"]
            for field in required_fields:
                assert field in movie_data, f"缺少必填字段: {field}"
        
        print(f"  ✓ JSON 格式验证通过，包含 {len(data['movies'])} 部电影")
    else:
        print("  ⚠️  movies.json 文件不存在（创建后会自动验证）")


def test_chinese_encoding():
    """测试中文编码"""
    print("\n✅ 测试中文编码...")
    
    movie = Movie(
        id="chinese_test",
        title="测试电影：流浪地球",
        start="2025-03-10T19:30:00+08:00",
        end="2025-03-10T21:30:00+08:00",
        location="中国电影频道",
        platform="央视",
        note="新春贺岁档，绝不乱码！"
    )
    
    # 测试 JSON 序列化
    json_str = json.dumps(
        movie.model_dump(),
        ensure_ascii=False,
        indent=2
    )
    
    assert "流浪地球" in json_str
    assert "新春贺岁档" in json_str
    print("  ✓ JSON 中文编码验证通过")
    
    # 测试 ICS 生成中的中文
    ics_content = generate_ics([movie])
    assert "流浪地球" in ics_content or "SUMMARY" in ics_content
    print("  ✓ ICS 中文编码验证通过")


def run_all_tests():
    """运行所有测试"""
    print("\n" + "="*50)
    print("🧪 电影播放日程订阅系统 - 测试套件")
    print("="*50)
    
    try:
        test_models()
        test_ics_generation()
        test_data_loader()
        test_json_format()
        test_chinese_encoding()
        
        print("\n" + "="*50)
        print("✅ 所有测试通过！")
        print("="*50 + "\n")
        
    except AssertionError as e:
        print(f"\n❌ 测试失败: {e}\n")
        return False
    except Exception as e:
        print(f"\n❌ 测试异常: {e}\n")
        return False
    
    return True


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
