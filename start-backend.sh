#!/bin/bash

# 单独启动后端服务

echo "================================"
echo "  启动后端服务"
echo "================================"
echo ""

cd backend

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
echo "📦 安装依赖..."
pip install -q -r requirements.txt

# 启动服务器
echo "🚀 启动 FastAPI 服务器"
echo ""
echo "📍 服务地址: http://localhost:8000"
echo "📍 API文档: http://localhost:8000/docs"
echo ""

uvicorn app.main:app --reload --port 8000

