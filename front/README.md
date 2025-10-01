# 待办事项应用 - 前端项目

一个基于 React 的现代化待办事项管理应用，提供完整的任务管理功能。

## ✨ 功能特性

- ✅ **添加待办事项** - 通过输入框快速添加新任务
- ✅ **标记完成** - 点击"完成"按钮标记任务状态，已完成任务显示删除线
- ✅ **删除任务** - 删除单个待办事项
- ✅ **过滤查看** - 支持"全部"、"未完成"、"已完成"三种过滤模式
- ✅ **批量清除** - 支持清除已完成的任务或清除全部任务
- ✅ **现代化UI** - 简洁美观的界面设计，良好的交互体验
- ✅ **响应式设计** - 适配桌面和移动设备

## 🛠️ 技术栈

- **框架**: React 18.2
- **构建工具**: Vite 5.0
- **HTTP客户端**: Axios 1.6
- **样式**: CSS3 (原生CSS，CSS变量)
- **语言**: JavaScript (ES6+)

## 📁 项目结构

```
front/
├── public/                # 静态资源
├── src/
│   ├── components/        # React组件
│   │   ├── TodoForm.jsx   # 输入表单组件
│   │   ├── TodoList.jsx   # 列表组件
│   │   ├── TodoItem.jsx   # 列表项组件
│   │   └── TodoFilter.jsx # 过滤器组件
│   ├── services/
│   │   └── api.js         # API调用封装
│   ├── App.jsx            # 主应用组件
│   ├── App.css            # 主样式文件
│   └── main.jsx           # 应用入口
├── index.html             # HTML模板
├── vite.config.js         # Vite配置
├── package.json           # 依赖配置
└── README.md              # 项目文档
```

## 🚀 快速开始

### 前置要求

- Node.js 16+ 
- npm 或 yarn

### 安装依赖

```bash
cd front
npm install
```

或使用 yarn:

```bash
cd front
yarn install
```

### 启动开发服务器

```bash
npm run dev
```

或使用 yarn:

```bash
yarn dev
```

开发服务器将在 `http://localhost:3000` 启动。

### 构建生产版本

```bash
npm run build
```

构建产物将生成在 `dist/` 目录。

### 预览生产版本

```bash
npm run preview
```

## 🔌 API接口

前端通过以下API与后端通信（需要后端服务运行在 `http://localhost:8000`）：

| 接口 | 方法 | 说明 |
|------|------|------|
| `/api/v1/todos` | GET | 获取待办事项列表 |
| `/api/v1/todos` | POST | 创建新待办事项 |
| `/api/v1/todos/{id}` | GET | 获取单个待办事项 |
| `/api/v1/todos/{id}` | PUT | 更新待办事项 |
| `/api/v1/todos/{id}/toggle` | PATCH | 切换完成状态 |
| `/api/v1/todos/{id}` | DELETE | 删除待办事项 |
| `/api/v1/todos/completed` | DELETE | 清除已完成 |
| `/api/v1/todos/all` | DELETE | 清除全部 |

详细API文档请参考 `doc/architecture.md`。

## 📦 组件说明

### App.jsx
主应用组件，负责：
- 管理全局状态（todos、filter、loading、error）
- 处理所有API调用
- 协调各子组件

### TodoForm.jsx
输入表单组件，功能：
- 提供输入框和添加按钮
- 输入验证（非空、长度限制）
- 添加后自动清空输入框

### TodoList.jsx
列表展示组件，功能：
- 渲染待办事项列表
- 处理空状态显示

### TodoItem.jsx
单个列表项组件，功能：
- 显示待办事项内容
- 提供"完成"和"删除"按钮
- 已完成状态样式（删除线、透明度）

### TodoFilter.jsx
过滤器组件，功能：
- 三个过滤按钮（全部、未完成、已完成）
- 显示各状态数量统计
- 清除已完成和清除全部按钮

## 🎨 样式特点

- **现代化设计**: 使用CSS变量统一配色方案
- **流畅动画**: 按钮悬停、列表项交互都有过渡效果
- **响应式布局**: 适配不同屏幕尺寸
- **良好的视觉反馈**: 按钮状态、悬停效果清晰明了

### 配色方案

```css
--primary-color: #4A90E2;      /* 主色调-蓝色 */
--success-color: #27AE60;      /* 成功-绿色 */
--danger-color: #E74C3C;       /* 危险-红色 */
--warning-color: #F39C12;      /* 警告-橙色 */
--text-color: #2C3E50;         /* 文字色 */
--bg-color: #F8F9FA;           /* 背景色 */
```

## 🔧 配置说明

### Vite代理配置

`vite.config.js` 中配置了API代理，将 `/api` 请求转发到后端服务器：

```javascript
server: {
  port: 3000,
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true,
    }
  }
}
```

## ⚙️ 环境要求

### 后端服务

前端应用需要后端服务同时运行。请确保：

1. 后端服务已启动在 `http://localhost:8000`
2. CORS已正确配置
3. 数据库已初始化

后端启动方法：

```bash
cd ../backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## 🐛 常见问题

### 无法连接到后端

**问题**: 页面加载失败，提示"加载待办事项失败"

**解决方案**:
1. 检查后端服务是否运行在 `http://localhost:8000`
2. 检查浏览器控制台是否有CORS错误
3. 确认后端CORS配置允许前端访问

### 添加待办事项失败

**问题**: 点击添加按钮没有反应或报错

**解决方案**:
1. 确保输入框不为空
2. 检查输入内容是否超过255字符
3. 查看浏览器控制台的错误信息

### 样式显示异常

**问题**: 页面样式混乱或按钮没有样式

**解决方案**:
1. 确保 `App.css` 已正确导入
2. 清除浏览器缓存
3. 检查开发者工具中的CSS是否加载成功

## 📝 开发建议

### 添加新功能

1. 在 `components/` 目录创建新组件
2. 如需新的API调用，在 `services/api.js` 中添加方法
3. 在 `App.jsx` 中集成新组件和状态管理

### 样式修改

1. 全局样式和颜色变量在 `App.css` 顶部
2. 组件特定样式紧随其后
3. 建议保持BEM或类似的命名规范

### 代码规范

- 使用函数式组件和Hooks
- 保持组件单一职责
- 适当添加注释
- 错误处理要完善

## 📄 许可证

MIT License

## 👥 贡献

欢迎提交 Issue 和 Pull Request！

## 📧 联系方式

如有问题，请联系开发团队。

---

**版本**: v1.0.0  
**最后更新**: 2025-10-01

