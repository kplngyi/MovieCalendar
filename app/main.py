"""
FastAPI 主应用
电影播放日程订阅系统
"""
from fastapi import FastAPI, HTTPException
from fastapi.responses import Response, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import os

from app.models import Movie, MovieResponse
from app.data_loader import load_movies
from app.ics_generator import generate_ics

# 创建 FastAPI 应用
app = FastAPI(
    title="电影播放日程订阅系统",
    description="支持网页查看和系统日历订阅",
    version="1.0.0"
)

# 添加 CORS 中间件，允许跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载静态文件目录
static_dir = Path(__file__).parent.parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")


@app.get("/")
async def root():
    """根路由，返回首页"""
    index_file = static_dir / "index.html"
    if index_file.exists():
        return FileResponse(index_file)
    return {"message": "电影播放日程订阅系统", "api_docs": "/docs"}


@app.get("/api/movies", response_model=MovieResponse)
async def get_movies():
    """
    获取电影日程列表
    
    Returns:
        包含电影列表的 JSON 响应
    """
    try:
        movies = load_movies()
        return MovieResponse(total=len(movies), movies=movies)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"加载电影数据失败: {str(e)}")


@app.get("/calendar.ics")
async def get_calendar():
    """
    获取 ICS 格式的日历文件
    支持 Apple 日历、Google 日历、Outlook 等订阅
    
    Returns:
        ICS 格式的日历文件
    """
    try:
        movies = load_movies()
        ics_content = generate_ics(movies, calendar_name="电影播放日程")
        
        # 设置正确的响应头，确保浏览器下载 ICS 文件
        return Response(
            content=ics_content,
            media_type="text/calendar;charset=utf-8",
            headers={
                "Content-Disposition": "attachment; filename=movies.ics",
                "Cache-Control": "no-cache, no-store, must-revalidate",
                "Pragma": "no-cache",
                "Expires": "0"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成日历失败: {str(e)}")


@app.get("/index.html")
@app.get("/home")
async def get_home():
    """获取首页"""
    static_dir = Path(__file__).parent.parent / "static"
    index_file = static_dir / "index.html"
    
    if index_file.exists():
        return FileResponse(str(index_file), media_type="text/html; charset=utf-8")
    else:
        raise HTTPException(status_code=404, detail="首页不存在")


@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
