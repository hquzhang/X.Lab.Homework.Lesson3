# 待办事项应用 - 后端 API

基于 FastAPI 和 SQLite 的待办事项管理系统后端服务。

## 技术栈

- **框架**: FastAPI 0.104+
- **数据库**: SQLite 3
- **ORM**: SQLAlchemy 2.0+
- **数据验证**: Pydantic 2.5+
- **Python**: 3.9+

## 项目结构

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 应用入口
│   ├── database.py          # 数据库配置
│   ├── models.py            # SQLAlchemy 模型
│   ├── schemas.py           # Pydantic 数据模式
│   ├── crud.py              # 数据库 CRUD 操作
│   └── routers/
│       ├── __init__.py
│       └── todos.py         # Todo 路由
├── tests/
│   ├── __init__.py
│   └── test_api.py          # API 测试
├── requirements.txt         # Python 依赖
├── README.md               # 本文档
└── todos.db                # SQLite 数据库文件（运行后自动生成）
```

## 快速开始

### 1. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 启动服务

```bash
# 开发模式（支持热重载）
uvicorn app.main:app --reload --port 8000

# 或指定主机地址
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 3. 访问 API 文档

服务启动后，访问以下地址：

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **根路径**: http://localhost:8000/

## API 接口

### 基础信息

- **Base URL**: `http://localhost:8000`
- **API 前缀**: `/api/v1`
- **数据格式**: JSON

### 接口列表

#### 1. 获取所有待办事项

```http
GET /api/v1/todos?status={filter}
```

**查询参数**:
- `status` (可选): `all` | `active` | `completed`

**响应示例**:
```json
{
  "code": 200,
  "message": "success",
  "data": [
    {
      "id": 1,
      "title": "学习 FastAPI",
      "completed": false,
      "created_at": "2025-10-01T10:00:00",
      "updated_at": "2025-10-01T10:00:00"
    }
  ]
}
```

#### 2. 创建待办事项

```http
POST /api/v1/todos
Content-Type: application/json

{
  "title": "新的待办事项"
}
```

**响应**: 201 Created

#### 3. 获取单个待办事项

```http
GET /api/v1/todos/{todo_id}
```

#### 4. 更新待办事项

```http
PUT /api/v1/todos/{todo_id}
Content-Type: application/json

{
  "title": "更新后的标题",
  "completed": true
}
```

#### 5. 切换完成状态

```http
PATCH /api/v1/todos/{todo_id}/toggle
```

#### 6. 删除单个待办事项

```http
DELETE /api/v1/todos/{todo_id}
```

#### 7. 清除已完成的待办事项

```http
DELETE /api/v1/todos/completed
```

#### 8. 清除所有待办事项

```http
DELETE /api/v1/todos/all
```

### 错误响应格式

```json
{
  "code": 404,
  "message": "待办事项不存在",
  "data": null
}
```

## 数据库

### 表结构

**todos 表**:

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER | 主键，自增 |
| title | VARCHAR(255) | 待办事项标题 |
| completed | BOOLEAN | 完成状态 (0=未完成, 1=已完成) |
| created_at | TIMESTAMP | 创建时间 |
| updated_at | TIMESTAMP | 更新时间 |

### 数据库文件

- 开发环境: `todos.db`
- 测试环境: `test.db`

数据库文件会在首次运行时自动创建。

## 测试

### 运行所有测试

```bash
# 在 backend 目录下
pytest

# 显示详细输出
pytest -v

# 显示测试覆盖率
pytest --cov=app tests/
```

### 测试内容

测试文件 `tests/test_api.py` 包含以下测试用例：

- ✅ 根路径访问
- ✅ 健康检查
- ✅ 创建待办事项
- ✅ 输入验证（空标题）
- ✅ 获取所有待办事项
- ✅ 过滤待办事项（全部/未完成/已完成）
- ✅ 获取单个待办事项
- ✅ 获取不存在的待办事项（404）
- ✅ 更新待办事项
- ✅ 切换完成状态
- ✅ 删除单个待办事项
- ✅ 清除已完成的待办事项
- ✅ 清除所有待办事项

## 使用示例

### 使用 cURL

```bash
# 创建待办事项
curl -X POST http://localhost:8000/api/v1/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "学习 FastAPI"}'

# 获取所有待办事项
curl http://localhost:8000/api/v1/todos

# 获取未完成的待办事项
curl http://localhost:8000/api/v1/todos?status=active

# 标记完成
curl -X PATCH http://localhost:8000/api/v1/todos/1/toggle

# 更新待办事项
curl -X PUT http://localhost:8000/api/v1/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"title": "学习 FastAPI 进阶", "completed": true}'

# 删除待办事项
curl -X DELETE http://localhost:8000/api/v1/todos/1
```

### 使用 Python requests

```python
import requests

BASE_URL = "http://localhost:8000/api/v1"

# 创建待办事项
response = requests.post(f"{BASE_URL}/todos", json={"title": "学习 Python"})
print(response.json())

# 获取所有待办事项
response = requests.get(f"{BASE_URL}/todos")
todos = response.json()["data"]
print(f"共有 {len(todos)} 个待办事项")

# 切换完成状态
todo_id = todos[0]["id"]
response = requests.patch(f"{BASE_URL}/todos/{todo_id}/toggle")
print(response.json())
```

### 使用 JavaScript fetch

```javascript
const BASE_URL = 'http://localhost:8000/api/v1';

// 创建待办事项
async function createTodo(title) {
  const response = await fetch(`${BASE_URL}/todos`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ title })
  });
  return response.json();
}

// 获取所有待办事项
async function getTodos(status = null) {
  const url = status 
    ? `${BASE_URL}/todos?status=${status}` 
    : `${BASE_URL}/todos`;
  const response = await fetch(url);
  return response.json();
}

// 切换完成状态
async function toggleTodo(id) {
  const response = await fetch(`${BASE_URL}/todos/${id}/toggle`, {
    method: 'PATCH'
  });
  return response.json();
}

// 删除待办事项
async function deleteTodo(id) {
  const response = await fetch(`${BASE_URL}/todos/${id}`, {
    method: 'DELETE'
  });
  return response.json();
}
```

## CORS 配置

当前配置允许所有来源访问（适用于开发环境）。

**生产环境建议**修改 `app/main.py` 中的 CORS 配置：

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # 指定前端域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

## 开发说明

### 代码规范

- 使用 Python 类型注解
- 遵循 PEP 8 代码风格
- 函数和类添加文档字符串
- 使用有意义的变量和函数名

### 常见问题

**Q: 如何重置数据库？**

A: 删除 `todos.db` 文件，重新启动服务即可自动创建新数据库。

```bash
rm todos.db
uvicorn app.main:app --reload
```

**Q: 如何修改数据库模型？**

A: 修改 `app/models.py` 后，删除数据库文件重新生成。生产环境建议使用 Alembic 进行数据库迁移。

**Q: 如何查看 SQL 执行日志？**

A: 在 `app/database.py` 的 `create_engine` 中添加 `echo=True` 参数：

```python
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True  # 打印 SQL 语句
)
```

## 部署

### 生产环境部署建议

1. **使用生产级 ASGI 服务器**:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

2. **使用 Gunicorn + Uvicorn**:
```bash
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

3. **使用 Docker**:
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

4. **配置环境变量**:
   - 将数据库 URL、CORS 配置等敏感信息移至环境变量
   - 使用 `.env` 文件管理配置

5. **添加日志记录**:
   - 配置 logging 模块
   - 记录 API 请求和错误信息

6. **启用 HTTPS**:
   - 使用 Nginx/Caddy 作为反向代理
   - 配置 SSL 证书

## 性能优化

- 数据库已添加索引（completed, created_at）
- 使用连接池管理数据库连接
- API 响应使用 Pydantic 模型进行序列化
- 考虑添加 Redis 缓存热点数据

## 依赖说明

| 包名 | 版本 | 用途 |
|------|------|------|
| fastapi | 0.104.1 | Web 框架 |
| uvicorn[standard] | 0.24.0 | ASGI 服务器 |
| sqlalchemy | 2.0.23 | ORM 框架 |
| pydantic | 2.5.0 | 数据验证 |
| python-multipart | 0.0.6 | 表单数据解析 |
| pytest | 7.4.3 | 测试框架 |
| httpx | 0.25.2 | HTTP 客户端（用于测试） |

## 许可证

MIT License

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request。

---

**版本**: v1.0  
**最后更新**: 2025-10-01


