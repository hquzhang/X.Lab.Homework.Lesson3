# 快速开始指南

这是一个5分钟快速上手指南，让你快速运行待办事项应用。

## 📋 前置要求

确保已安装以下软件：

- ✅ **Python 3.9+** - [下载地址](https://www.python.org/downloads/)
- ✅ **Node.js 16+** - [下载地址](https://nodejs.org/)

验证安装：
```bash
python3 --version  # 或 python --version (Windows)
node --version
npm --version
```

## 🚀 方法一：一键启动（推荐）

### Mac/Linux

```bash
./start.sh
```

### Windows

双击 `start.bat` 或在命令行运行：
```bash
start.bat
```

这将自动：
1. 创建虚拟环境
2. 安装所有依赖
3. 启动后端服务（端口8000）
4. 启动前端应用（端口3000）

## 🛠️ 方法二：手动启动

### 步骤1：启动后端

打开终端/命令行，执行：

**Mac/Linux:**
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Windows:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 步骤2：启动前端

打开**新的**终端窗口，执行：

```bash
cd front
npm install
npm run dev
```

## 🎯 访问应用

启动成功后，在浏览器中打开：

- **前端应用**: http://localhost:3000
- **后端API**: http://localhost:8000
- **API文档**: http://localhost:8000/docs

## 📖 使用指南

### 1. 添加待办事项
- 在输入框中输入任务内容
- 点击"添加"按钮

### 2. 标记完成
- 点击任务旁的"完成"按钮
- 已完成的任务会显示删除线

### 3. 删除任务
- 点击任务旁的"删除"按钮
- 确认后删除

### 4. 过滤查看
- 点击"全部"查看所有任务
- 点击"未完成"仅查看未完成任务
- 点击"已完成"仅查看已完成任务

### 5. 批量操作
- **清除已完成**: 删除所有已完成的任务
- **清除全部**: 删除所有任务（谨慎使用）

## 🔧 常见问题

### 端口被占用

**问题**: 错误提示端口8000或3000已被占用

**解决**:
- 查找占用端口的进程并关闭
- 或修改端口号：
  - 后端: `uvicorn app.main:app --reload --port 8001`
  - 前端: 在 `front/vite.config.js` 中修改 `server.port`

### 依赖安装失败

**问题**: pip或npm安装依赖失败

**解决**:
- 确保网络连接正常
- Python: 尝试使用镜像源 `pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple`
- Node: 尝试使用淘宝镜像 `npm install --registry=https://registry.npmmirror.com`

### 前端无法连接后端

**问题**: 前端页面报错"加载待办事项失败"

**解决**:
1. 确保后端服务正在运行（访问 http://localhost:8000/docs）
2. 检查浏览器控制台是否有CORS错误
3. 确认后端端口是8000

### Python虚拟环境问题

**问题**: 找不到uvicorn或其他命令

**解决**:
- 确保已激活虚拟环境
- Mac/Linux: `source venv/bin/activate`
- Windows: `venv\Scripts\activate`
- 激活后命令行前应显示 `(venv)`

## 🎓 下一步

- 📖 阅读完整文档: [README.md](README.md)
- 🏗️ 了解架构设计: [doc/architecture.md](doc/architecture.md)
- 🔌 查看API文档: http://localhost:8000/docs

## 💡 提示

- 修改代码后，后端和前端都会自动重新加载
- 后端使用 `--reload` 模式，修改Python代码即时生效
- 前端使用 Vite HMR，修改React代码即时更新

## 🛑 停止服务

- **Mac/Linux**: 在终端按 `Ctrl + C`
- **Windows (一键启动)**: 关闭对应的命令行窗口
- **手动启动**: 在每个终端窗口按 `Ctrl + C`

---

🎉 **开始使用你的待办事项应用吧！**

