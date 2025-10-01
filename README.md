# 待办事项应用 - 全栈项目

一个基于 React + FastAPI + SQLite 的现代化全栈待办事项管理应用。

## 📖 项目简介

这是一个功能完整的待办事项管理系统，采用前后端分离架构：
- **前端**: React + Vite，提供现代化的用户界面
- **后端**: FastAPI + SQLAlchemy，提供RESTful API服务
- **数据库**: SQLite，轻量级数据存储

## ✨ 核心功能

### 基础功能
- ✅ 添加待办事项
- ✅ 标记完成/取消完成
- ✅ 删除待办事项
- ✅ 任务列表展示

### 高级功能
- 🔍 **智能过滤**: 支持查看全部、未完成、已完成任务
- 🗑️ **批量清除**: 清除已完成或清除全部任务
- 📊 **实时统计**: 显示各状态任务数量
- 🎨 **现代UI**: 简洁美观的界面设计
- 📱 **响应式**: 完美适配桌面和移动端

## 🏗️ 项目结构

```
Lesson3/
├── backend/                # 后端目录
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py        # FastAPI 应用入口
│   │   ├── database.py    # 数据库配置
│   │   ├── models.py      # SQLAlchemy 模型
│   │   ├── schemas.py     # Pydantic 模式
│   │   ├── crud.py        # 数据库操作
│   │   └── routers/
│   │       └── todos.py   # Todo 路由
│   ├── tests/             # 测试文件
│   ├── requirements.txt   # Python 依赖
│   ├── todos.db          # SQLite 数据库
│   └── README.md         # 后端文档
│
├── front/                 # 前端目录
│   ├── src/
│   │   ├── components/   # React组件
│   │   │   ├── TodoForm.jsx
│   │   │   ├── TodoList.jsx
│   │   │   ├── TodoItem.jsx
│   │   │   └── TodoFilter.jsx
│   │   ├── services/
│   │   │   └── api.js    # API调用
│   │   ├── App.jsx       # 主组件
│   │   ├── App.css       # 样式
│   │   └── main.jsx      # 入口
│   ├── package.json      # Node 依赖
│   └── README.md         # 前端文档
│
└── doc/                   # 文档目录
    ├── req.md            # 需求说明
    └── architecture.md   # 架构文档
```

## 🚀 快速开始

> 💡 **新手推荐**: 查看 [快速开始指南](QUICKSTART.md) 获得5分钟上手教程！

### 前置要求

- **Python**: 3.9+
- **Node.js**: 16+
- **npm** 或 **yarn**

### 1️⃣ 启动后端服务

```bash
# 进入后端目录
cd backend

# 安装Python依赖
pip install -r requirements.txt

# 启动FastAPI服务器
uvicorn app.main:app --reload --port 8000
```

后端服务将运行在: `http://localhost:8000`

API文档: `http://localhost:8000/docs`

### 2️⃣ 启动前端应用

打开新的终端窗口：

```bash
# 进入前端目录
cd front

# 安装Node依赖
npm install

# 启动开发服务器
npm run dev
```

前端应用将运行在: `http://localhost:3000`

### 3️⃣ 访问应用

在浏览器中打开 `http://localhost:3000`，开始使用待办事项应用！

## 🔌 API接口

### 基础信息
- **Base URL**: `http://localhost:8000`
- **API 前缀**: `/api/v1`
- **数据格式**: JSON

### 主要接口

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/v1/todos` | GET | 获取待办事项列表（支持status参数过滤） |
| `/api/v1/todos` | POST | 创建新待办事项 |
| `/api/v1/todos/{id}` | GET | 获取单个待办事项 |
| `/api/v1/todos/{id}` | PUT | 更新待办事项 |
| `/api/v1/todos/{id}/toggle` | PATCH | 切换完成状态 |
| `/api/v1/todos/{id}` | DELETE | 删除单个待办事项 |
| `/api/v1/todos/completed` | DELETE | 清除已完成的待办事项 |
| `/api/v1/todos/all` | DELETE | 清除全部待办事项 |

详细API文档请参考: [架构文档](doc/architecture.md)

## 🗄️ 数据库设计

### todos 表结构

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键ID（自增） |
| title | VARCHAR(255) | 待办事项标题 |
| completed | BOOLEAN | 完成状态 |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |

## 🛠️ 技术栈

### 前端技术
- **React** 18.2 - UI框架
- **Vite** 5.0 - 构建工具
- **Axios** 1.6 - HTTP客户端
- **CSS3** - 样式（原生CSS + CSS变量）

### 后端技术
- **FastAPI** 0.104+ - Web框架
- **SQLAlchemy** 2.0+ - ORM
- **Pydantic** - 数据验证
- **Uvicorn** - ASGI服务器

### 数据库
- **SQLite** 3 - 轻量级数据库

## 📚 文档

- [需求说明](doc/req.md) - 项目需求文档
- [架构文档](doc/architecture.md) - 详细技术架构
- [后端文档](backend/README.md) - 后端开发文档
- [前端文档](front/README.md) - 前端开发文档

## 🧪 测试

### 后端测试

```bash
cd backend
pytest tests/
```

### API文档测试

访问 `http://localhost:8000/docs` 使用Swagger UI测试API

## 🎨 界面预览

### 主要特性
- **居中布局**: 最大宽度800px，完美适配各种屏幕
- **现代配色**: 蓝色主题，清晰的视觉层次
- **流畅动画**: 按钮悬停、过渡效果
- **响应式**: 移动端友好设计

### 配色方案
- 主色调: `#4A90E2` (蓝色)
- 成功色: `#27AE60` (绿色)
- 危险色: `#E74C3C` (红色)
- 警告色: `#F39C12` (橙色)

## 🔧 开发指南

### 添加新功能

1. **后端**: 
   - 在 `backend/app/crud.py` 添加数据操作
   - 在 `backend/app/routers/todos.py` 添加路由
   - 更新 `schemas.py` 定义数据模型

2. **前端**:
   - 在 `front/src/services/api.js` 添加API调用
   - 创建或更新相应组件
   - 在 `App.jsx` 中集成

### 代码规范

- Python: PEP 8
- JavaScript: ES6+
- 组件: 函数式组件 + Hooks
- 样式: BEM命名规范

## 🐛 故障排查

### 后端无法启动
- 检查Python版本 (需要3.9+)
- 确认依赖已安装: `pip install -r requirements.txt`
- 检查端口8000是否被占用

### 前端无法连接后端
- 确保后端服务已启动
- 检查CORS配置
- 验证API地址: `http://localhost:8000`

### 数据库错误
- 删除 `todos.db` 重新创建
- 检查数据库权限
- 查看日志输出

## 📦 生产部署

### 后端部署
```bash
# 使用Gunicorn + Uvicorn Workers
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
```

### 前端部署
```bash
# 构建生产版本
cd front
npm run build

# 部署dist目录到静态服务器（Nginx/Apache）
```

### 建议
- 使用PostgreSQL/MySQL替代SQLite（生产环境）
- 配置HTTPS
- 启用Gzip压缩
- 设置反向代理（Nginx）
- 配置环境变量管理

## 🔐 安全建议

- ✅ 输入验证和清理
- ✅ CORS配置
- ✅ SQL注入防护（ORM参数化查询）
- ✅ XSS防护
- ⚠️ 添加请求限流（生产环境）
- ⚠️ 添加用户认证（扩展功能）

## 🚀 后续扩展

### 功能扩展
- [ ] 用户认证和授权
- [ ] 任务分类/标签
- [ ] 优先级设置
- [ ] 截止日期提醒
- [ ] 多用户协作
- [ ] 任务搜索功能

### 技术升级
- [ ] TypeScript迁移
- [ ] 状态管理（Redux/Zustand）
- [ ] 实时同步（WebSocket）
- [ ] PWA支持
- [ ] Docker容器化

## 📄 许可证

MIT License

## 👥 贡献

欢迎提交Issue和Pull Request！

### 贡献步骤
1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📞 联系方式

如有问题或建议，请联系开发团队。

---

**版本**: v1.0.0  
**最后更新**: 2025-10-01  
**维护者**: 开发团队

⭐ 如果这个项目对你有帮助，欢迎给个Star！

