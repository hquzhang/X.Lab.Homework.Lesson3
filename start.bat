@echo off
REM 待办事项应用启动脚本 (Windows)

echo ================================
echo   待办事项应用 - 启动脚本
echo ================================
echo.

REM 检查 Python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ 错误: 未找到 Python，请先安装 Python 3.9+
    pause
    exit /b 1
)

REM 检查 Node.js
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ 错误: 未找到 Node.js，请先安装 Node.js 16+
    pause
    exit /b 1
)

echo ✅ 环境检查通过
echo.

REM 启动后端
echo 📦 启动后端服务...
cd backend

REM 创建虚拟环境（如果不存在）
if not exist "venv" (
    echo 创建虚拟环境...
    python -m venv venv
)

call venv\Scripts\activate.bat

REM 安装依赖
echo 安装后端依赖...
pip install -q -r requirements.txt

REM 启动后端服务器（后台运行）
echo 🚀 启动 FastAPI 服务器 (http://localhost:8000)
start "Backend Server" cmd /k "venv\Scripts\activate.bat && uvicorn app.main:app --reload --port 8000"

cd ..

REM 等待后端启动
timeout /t 3 /nobreak >nul

REM 启动前端
echo.
echo 📦 启动前端应用...
cd front

REM 安装依赖（如果需要）
if not exist "node_modules" (
    echo 安装前端依赖...
    call npm install
)

REM 启动前端服务器
echo 🚀 启动前端开发服务器 (http://localhost:3000)
start "Frontend Server" cmd /k "npm run dev"

cd ..

echo.
echo ================================
echo ✅ 应用启动成功！
echo ================================
echo.
echo 📍 前端地址: http://localhost:3000
echo 📍 后端地址: http://localhost:8000
echo 📍 API文档: http://localhost:8000/docs
echo.
echo 关闭对应的命令行窗口以停止服务
echo.
pause

