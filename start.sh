#!/bin/bash

# 待办事项应用启动脚本

echo "================================"
echo "  待办事项应用 - 启动脚本"
echo "================================"
echo ""

# 检查 Python
if ! command -v python3 &> /dev/null; then
    echo "❌ 错误: 未找到 Python3，请先安装 Python 3.9+"
    exit 1
fi

# 检查 Node.js
if ! command -v node &> /dev/null; then
    echo "❌ 错误: 未找到 Node.js，请先安装 Node.js 16+"
    exit 1
fi

echo "✅ 环境检查通过"
echo ""

# 启动后端
echo "📦 启动后端服务..."
cd backend

# 检查是否已安装依赖
if [ ! -d "venv" ]; then
    echo "创建虚拟环境..."
    python3 -m venv venv
fi

source venv/bin/activate

# 安装依赖
pip install -q -r requirements.txt

# 启动后端服务器（后台运行）
echo "🚀 启动 FastAPI 服务器 (http://localhost:8000)"
uvicorn app.main:app --reload --port 8000 &
BACKEND_PID=$!

cd ..

# 等待后端启动
sleep 3

# 启动前端
echo ""
echo "📦 启动前端应用..."
cd front

# 检查是否已安装依赖
if [ ! -d "node_modules" ]; then
    echo "安装前端依赖..."
    npm install
fi

# 启动前端服务器
echo "🚀 启动前端开发服务器 (http://localhost:3000)"
npm run dev &
FRONTEND_PID=$!

cd ..

echo ""
echo "================================"
echo "✅ 应用启动成功！"
echo "================================"
echo ""
echo "📍 前端地址: http://localhost:3000"
echo "📍 后端地址: http://localhost:8000"
echo "📍 API文档: http://localhost:8000/docs"
echo ""
echo "按 Ctrl+C 停止所有服务"
echo ""

# 等待用户中断
wait $FRONTEND_PID $BACKEND_PID

