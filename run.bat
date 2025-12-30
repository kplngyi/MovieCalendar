#!/bin/bash

# 电影播放日程订阅系统 - Windows 启动脚本

@echo off
REM 检查 Python 版本
python --version

REM 创建虚拟环境（如果不存在）
if not exist "venv" (
    echo 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
call venv\Scripts\activate.bat

REM 安装依赖
echo 安装依赖...
pip install -r requirements.txt

REM 启动应用
echo 启动应用...
echo 访问地址: http://localhost:8000
echo API 文档: http://localhost:8000/docs
echo 日历订阅: http://localhost:8000/calendar.ics

uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

pause
