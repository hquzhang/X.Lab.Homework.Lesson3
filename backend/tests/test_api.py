"""API 测试"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import Base, get_db

# 创建测试数据库
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 创建测试表
Base.metadata.create_all(bind=engine)


def override_get_db():
    """覆盖数据库依赖项"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(autouse=True)
def cleanup():
    """每次测试后清理数据库"""
    yield
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_root():
    """测试根路径"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    """测试健康检查"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_todo():
    """测试创建待办事项"""
    response = client.post(
        "/api/v1/todos",
        json={"title": "测试任务"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["code"] == 201
    assert data["message"] == "创建成功"
    assert data["data"]["title"] == "测试任务"
    assert data["data"]["completed"] is False


def test_create_todo_empty_title():
    """测试创建空标题的待办事项（应该失败）"""
    response = client.post(
        "/api/v1/todos",
        json={"title": ""}
    )
    assert response.status_code == 422  # Validation error


def test_get_todos():
    """测试获取所有待办事项"""
    # 创建几个测试数据
    client.post("/api/v1/todos", json={"title": "任务1"})
    client.post("/api/v1/todos", json={"title": "任务2"})
    
    response = client.get("/api/v1/todos")
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == 200
    assert len(data["data"]) == 2


def test_get_todos_with_filter():
    """测试过滤获取待办事项"""
    # 创建一个已完成和一个未完成的任务
    todo1 = client.post("/api/v1/todos", json={"title": "任务1"}).json()["data"]
    client.post("/api/v1/todos", json={"title": "任务2"})
    
    # 标记第一个为已完成
    client.patch(f"/api/v1/todos/{todo1['id']}/toggle")
    
    # 测试过滤已完成的
    response = client.get("/api/v1/todos?status=completed")
    assert response.status_code == 200
    assert len(response.json()["data"]) == 1
    
    # 测试过滤未完成的
    response = client.get("/api/v1/todos?status=active")
    assert response.status_code == 200
    assert len(response.json()["data"]) == 1


def test_get_todo_by_id():
    """测试获取单个待办事项"""
    # 创建测试数据
    create_response = client.post("/api/v1/todos", json={"title": "测试任务"})
    todo_id = create_response.json()["data"]["id"]
    
    response = client.get(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == 200
    assert data["data"]["title"] == "测试任务"


def test_get_todo_not_found():
    """测试获取不存在的待办事项"""
    response = client.get("/api/v1/todos/9999")
    assert response.status_code == 404


def test_update_todo():
    """测试更新待办事项"""
    # 创建测试数据
    create_response = client.post("/api/v1/todos", json={"title": "原标题"})
    todo_id = create_response.json()["data"]["id"]
    
    # 更新
    response = client.put(
        f"/api/v1/todos/{todo_id}",
        json={"title": "新标题", "completed": True}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["code"] == 200
    assert data["data"]["title"] == "新标题"
    assert data["data"]["completed"] is True


def test_toggle_todo():
    """测试切换待办事项状态"""
    # 创建测试数据
    create_response = client.post("/api/v1/todos", json={"title": "测试任务"})
    todo_id = create_response.json()["data"]["id"]
    
    # 第一次切换：未完成 -> 已完成
    response = client.patch(f"/api/v1/todos/{todo_id}/toggle")
    assert response.status_code == 200
    assert response.json()["data"]["completed"] is True
    
    # 第二次切换：已完成 -> 未完成
    response = client.patch(f"/api/v1/todos/{todo_id}/toggle")
    assert response.status_code == 200
    assert response.json()["data"]["completed"] is False


def test_delete_todo():
    """测试删除单个待办事项"""
    # 创建测试数据
    create_response = client.post("/api/v1/todos", json={"title": "测试任务"})
    todo_id = create_response.json()["data"]["id"]
    
    # 删除
    response = client.delete(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 200
    assert response.json()["code"] == 200
    
    # 确认已删除
    response = client.get(f"/api/v1/todos/{todo_id}")
    assert response.status_code == 404


def test_delete_completed_todos():
    """测试清除已完成的待办事项"""
    # 创建多个任务
    todo1 = client.post("/api/v1/todos", json={"title": "任务1"}).json()["data"]
    client.post("/api/v1/todos", json={"title": "任务2"})
    todo3 = client.post("/api/v1/todos", json={"title": "任务3"}).json()["data"]
    
    # 标记部分为已完成
    client.patch(f"/api/v1/todos/{todo1['id']}/toggle")
    client.patch(f"/api/v1/todos/{todo3['id']}/toggle")
    
    # 清除已完成的
    response = client.delete("/api/v1/todos/completed")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["deleted_count"] == 2
    
    # 确认只剩未完成的
    response = client.get("/api/v1/todos")
    assert len(response.json()["data"]) == 1


def test_delete_all_todos():
    """测试清除所有待办事项"""
    # 创建多个任务
    client.post("/api/v1/todos", json={"title": "任务1"})
    client.post("/api/v1/todos", json={"title": "任务2"})
    client.post("/api/v1/todos", json={"title": "任务3"})
    
    # 清除所有
    response = client.delete("/api/v1/todos/all")
    assert response.status_code == 200
    data = response.json()
    assert data["data"]["deleted_count"] == 3
    
    # 确认全部删除
    response = client.get("/api/v1/todos")
    assert len(response.json()["data"]) == 0


