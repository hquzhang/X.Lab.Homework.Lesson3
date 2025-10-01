#!/bin/bash

# 单独启动前端应用

echo "================================"
echo "  启动前端应用"
echo "================================"
echo ""

cd front

# 检查依赖
if [ ! -d "node_modules" ]; then
    echo "📦 安装依赖..."
    npm install
fi

# 启动开发服务器
echo "🚀 启动前端开发服务器"
echo ""
echo "📍 应用地址: http://localhost:3000"
echo ""

npm run dev

