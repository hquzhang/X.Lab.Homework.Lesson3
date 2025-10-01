# 待办事项应用 - 技术架构文档

## 1. 项目概述

本项目是一个全栈待办事项管理应用，采用前后端分离架构，提供完整的任务管理功能。

## 2. 技术栈

### 2.1 前端技术栈
- **框架**: React 18+
- **语言**: JavaScript/TypeScript (推荐)
- **状态管理**: React Hooks (useState, useEffect)
- **HTTP客户端**: Axios / Fetch API
- **样式**: CSS3 (原生CSS模块化)
- **构建工具**: Vite / Create React App

### 2.2 后端技术栈
- **框架**: FastAPI 0.104+
- **语言**: Python 3.9+
- **ORM**: SQLAlchemy 2.0+
- **数据验证**: Pydantic
- **CORS**: fastapi-cors-middleware
- **异步支持**: asyncio

### 2.3 数据库
- **数据库**: SQLite 3
- **数据库文件**: `todos.db`
- **ORM**: SQLAlchemy

## 3. 项目结构

```
Lesson3/
├── backend/                    # 后端目录
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI 应用入口
│   │   ├── database.py        # 数据库配置
│   │   ├── models.py          # SQLAlchemy 模型
│   │   ├── schemas.py         # Pydantic 模式
│   │   ├── crud.py            # 数据库操作
│   │   └── routers/
│   │       └── todos.py       # Todo 路由
│   ├── requirements.txt       # Python 依赖
│   └── todos.db              # SQLite 数据库文件
│
└── front/                     # 前端目录
    ├── public/
    ├── src/
    │   ├── components/
    │   │   ├── TodoForm.jsx   # 输入表单组件
    │   │   ├── TodoList.jsx   # 列表组件
    │   │   ├── TodoItem.jsx   # 列表项组件
    │   │   └── TodoFilter.jsx # 过滤器组件
    │   ├── services/
    │   │   └── api.js         # API 调用封装
    │   ├── App.jsx            # 主应用组件
    │   ├── App.css            # 主样式文件
    │   └── main.jsx           # 应用入口
    └── package.json           # Node 依赖
```

## 4. 数据库设计

### 4.1 表结构设计

#### todos 表

| 字段名 | 数据类型 | 约束 | 说明 |
|--------|----------|------|------|
| id | INTEGER | PRIMARY KEY AUTOINCREMENT | 主键ID |
| title | VARCHAR(255) | NOT NULL | 待办事项标题 |
| completed | BOOLEAN | NOT NULL DEFAULT 0 | 完成状态 (0:未完成, 1:已完成) |
| created_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | NOT NULL DEFAULT CURRENT_TIMESTAMP | 更新时间 |

### 4.2 SQL 建表语句

```sql
-- 创建待办事项表
CREATE TABLE IF NOT EXISTS todos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR(255) NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT 0,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- 创建索引以提升查询性能
CREATE INDEX IF NOT EXISTS idx_todos_completed ON todos(completed);
CREATE INDEX IF NOT EXISTS idx_todos_created_at ON todos(created_at DESC);

-- 创建触发器自动更新 updated_at 字段
CREATE TRIGGER IF NOT EXISTS update_todos_timestamp 
AFTER UPDATE ON todos
FOR EACH ROW
BEGIN
    UPDATE todos SET updated_at = CURRENT_TIMESTAMP WHERE id = NEW.id;
END;
```

## 5. API 接口设计

### 5.1 基础信息
- **Base URL**: `http://localhost:8000`
- **API 前缀**: `/api/v1`
- **数据格式**: JSON
- **字符编码**: UTF-8

### 5.2 接口列表

#### 5.2.1 获取所有待办事项
```
GET /api/v1/todos
```

**查询参数**:
| 参数 | 类型 | 必填 | 说明 |
|------|------|------|------|
| status | string | 否 | 过滤条件: "all"(全部), "active"(未完成), "completed"(已完成) |

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": [
        {
            "id": 1,
            "title": "学习 React",
            "completed": false,
            "created_at": "2025-10-01T10:00:00",
            "updated_at": "2025-10-01T10:00:00"
        },
        {
            "id": 2,
            "title": "完成作业",
            "completed": true,
            "created_at": "2025-10-01T11:00:00",
            "updated_at": "2025-10-01T11:30:00"
        }
    ]
}
```

#### 5.2.2 创建待办事项
```
POST /api/v1/todos
```

**请求体**:
```json
{
    "title": "新的待办事项"
}
```

**响应示例**:
```json
{
    "code": 201,
    "message": "创建成功",
    "data": {
        "id": 3,
        "title": "新的待办事项",
        "completed": false,
        "created_at": "2025-10-01T12:00:00",
        "updated_at": "2025-10-01T12:00:00"
    }
}
```

#### 5.2.3 获取单个待办事项
```
GET /api/v1/todos/{todo_id}
```

**路径参数**:
| 参数 | 类型 | 说明 |
|------|------|------|
| todo_id | integer | 待办事项ID |

**响应示例**:
```json
{
    "code": 200,
    "message": "success",
    "data": {
        "id": 1,
        "title": "学习 React",
        "completed": false,
        "created_at": "2025-10-01T10:00:00",
        "updated_at": "2025-10-01T10:00:00"
    }
}
```

#### 5.2.4 更新待办事项
```
PUT /api/v1/todos/{todo_id}
```

**路径参数**:
| 参数 | 类型 | 说明 |
|------|------|------|
| todo_id | integer | 待办事项ID |

**请求体**:
```json
{
    "title": "更新后的标题",
    "completed": true
}
```

**响应示例**:
```json
{
    "code": 200,
    "message": "更新成功",
    "data": {
        "id": 1,
        "title": "更新后的标题",
        "completed": true,
        "created_at": "2025-10-01T10:00:00",
        "updated_at": "2025-10-01T12:30:00"
    }
}
```

#### 5.2.5 标记完成/取消完成
```
PATCH /api/v1/todos/{todo_id}/toggle
```

**路径参数**:
| 参数 | 类型 | 说明 |
|------|------|------|
| todo_id | integer | 待办事项ID |

**响应示例**:
```json
{
    "code": 200,
    "message": "状态已更新",
    "data": {
        "id": 1,
        "title": "学习 React",
        "completed": true,
        "created_at": "2025-10-01T10:00:00",
        "updated_at": "2025-10-01T13:00:00"
    }
}
```

#### 5.2.6 删除单个待办事项
```
DELETE /api/v1/todos/{todo_id}
```

**路径参数**:
| 参数 | 类型 | 说明 |
|------|------|------|
| todo_id | integer | 待办事项ID |

**响应示例**:
```json
{
    "code": 200,
    "message": "删除成功",
    "data": null
}
```

#### 5.2.7 清除已完成的待办事项
```
DELETE /api/v1/todos/completed
```

**响应示例**:
```json
{
    "code": 200,
    "message": "已清除 3 个已完成的待办事项",
    "data": {
        "deleted_count": 3
    }
}
```

#### 5.2.8 清除全部待办事项
```
DELETE /api/v1/todos/all
```

**响应示例**:
```json
{
    "code": 200,
    "message": "已清除所有待办事项",
    "data": {
        "deleted_count": 10
    }
}
```

### 5.3 错误响应格式

```json
{
    "code": 404,
    "message": "待办事项不存在",
    "data": null
}
```

**常见错误码**:
| 状态码 | 说明 |
|--------|------|
| 400 | 请求参数错误 |
| 404 | 资源不存在 |
| 500 | 服务器内部错误 |

## 6. 前端设计规范

### 6.1 组件设计

#### 6.1.1 主应用组件 (App)
- 管理全局状态
- 协调各子组件
- 处理API调用

#### 6.1.2 输入表单组件 (TodoForm)
- 输入框：最大长度 255 字符
- 添加按钮：点击触发添加事件
- 输入验证：不允许空白字符

#### 6.1.3 列表组件 (TodoList)
- 展示待办事项列表
- 根据过滤条件显示

#### 6.1.4 列表项组件 (TodoItem)
- 显示待办内容
- 完成按钮：切换完成状态
- 删除按钮：移除该项
- completed 类：文字划线效果

#### 6.1.5 过滤器组件 (TodoFilter)
- 全部 / 未完成 / 已完成 切换
- 清除已完成按钮
- 清除全部按钮

### 6.2 样式规范

#### 6.2.1 布局
- 主体居中显示
- 最大宽度：800px
- 响应式设计

#### 6.2.2 配色方案（建议）
```css
:root {
    --primary-color: #4A90E2;      /* 主色调 */
    --success-color: #27AE60;      /* 完成色 */
    --danger-color: #E74C3C;       /* 删除色 */
    --text-color: #2C3E50;         /* 文字色 */
    --bg-color: #F8F9FA;           /* 背景色 */
    --border-color: #E0E0E0;       /* 边框色 */
    --hover-bg: #F0F0F0;           /* 悬停背景 */
}
```

#### 6.2.3 交互效果
- 按钮悬停：背景色变化、轻微缩放
- 列表项悬停：背景色高亮
- 完成状态：文字划线、透明度降低
- 过渡动画：0.2s ease

## 7. 开发流程

### 7.1 后端开发步骤
1. 安装 Python 依赖
2. 配置数据库连接
3. 创建数据库模型
4. 实现 CRUD 操作
5. 创建 API 路由
6. 配置 CORS
7. 测试 API 接口

### 7.2 前端开发步骤
1. 创建 React 项目
2. 设计组件结构
3. 实现 API 调用服务
4. 开发各功能组件
5. 编写样式文件
6. 集成测试

### 7.3 依赖安装

#### 后端依赖 (requirements.txt)
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
pydantic==2.5.0
python-multipart==0.0.6
```

#### 前端依赖
```bash
npm install axios
# 或
yarn add axios
```

## 8. 部署说明

### 8.1 本地开发

**后端启动**:
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**前端启动**:
```bash
cd front
npm install
npm run dev
```

### 8.2 生产环境建议
- 使用 Nginx 反向代理
- 配置 HTTPS
- 使用 PostgreSQL/MySQL 替代 SQLite（可选）
- 配置环境变量管理敏感信息
- 启用日志记录
- 实现错误监控

## 9. 安全考虑

1. **输入验证**: 对所有用户输入进行验证和清理
2. **CORS 配置**: 仅允许信任的源
3. **SQL 注入防护**: 使用 ORM 参数化查询
4. **XSS 防护**: 对输出内容进行转义
5. **请求限流**: 防止 API 滥用

## 10. 性能优化

1. **前端优化**:
   - 使用 React.memo 避免不必要的渲染
   - 实现虚拟滚动（列表较长时）
   - 启用 Gzip 压缩

2. **后端优化**:
   - 数据库索引优化
   - 响应数据分页（可选）
   - 启用 HTTP 缓存

## 11. 测试策略

### 11.1 后端测试
- 单元测试：pytest
- API 测试：FastAPI TestClient
- 覆盖率目标：80%+

### 11.2 前端测试
- 组件测试：React Testing Library
- E2E 测试：Cypress/Playwright（可选）

## 12. 版本控制

### 12.1 Git 分支策略
- `main`: 主分支
- `develop`: 开发分支
- `feature/*`: 功能分支
- `bugfix/*`: 修复分支

### 12.2 提交规范
```
feat: 新功能
fix: 修复bug
docs: 文档更新
style: 代码格式调整
refactor: 重构
test: 测试相关
chore: 构建/工具相关
```

## 13. 后续扩展建议

1. **功能扩展**:
   - 用户认证和授权
   - 任务分类/标签
   - 任务优先级
   - 截止日期提醒
   - 多用户协作

2. **技术升级**:
   - TypeScript 迁移
   - 状态管理库（Redux/Zustand）
   - 实时同步（WebSocket）
   - PWA 支持
   - 移动端适配

---

**文档版本**: v1.0  
**最后更新**: 2025-10-01  
**维护者**: 开发团队


