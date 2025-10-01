"""数据库 CRUD 操作"""
from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional


def get_todos(db: Session, status: Optional[str] = None) -> List[models.Todo]:
    """
    获取待办事项列表
    
    Args:
        db: 数据库会话
        status: 过滤条件 ("all", "active", "completed")
    
    Returns:
        待办事项列表
    """
    query = db.query(models.Todo)
    
    if status == "active":
        query = query.filter(models.Todo.completed == False)
    elif status == "completed":
        query = query.filter(models.Todo.completed == True)
    # "all" 或 None 返回所有记录
    
    return query.order_by(models.Todo.created_at.desc()).all()


def get_todo_by_id(db: Session, todo_id: int) -> Optional[models.Todo]:
    """
    根据 ID 获取单个待办事项
    
    Args:
        db: 数据库会话
        todo_id: 待办事项 ID
    
    Returns:
        待办事项对象或 None
    """
    return db.query(models.Todo).filter(models.Todo.id == todo_id).first()


def create_todo(db: Session, todo: schemas.TodoCreate) -> models.Todo:
    """
    创建新的待办事项
    
    Args:
        db: 数据库会话
        todo: 待办事项创建数据
    
    Returns:
        创建的待办事项对象
    """
    db_todo = models.Todo(
        title=todo.title,
        completed=False
    )
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo


def update_todo(db: Session, todo_id: int, todo: schemas.TodoUpdate) -> Optional[models.Todo]:
    """
    更新待办事项
    
    Args:
        db: 数据库会话
        todo_id: 待办事项 ID
        todo: 更新数据
    
    Returns:
        更新后的待办事项对象或 None
    """
    db_todo = get_todo_by_id(db, todo_id)
    if db_todo is None:
        return None
    
    # 只更新提供的字段
    update_data = todo.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_todo, key, value)
    
    db.commit()
    db.refresh(db_todo)
    return db_todo


def toggle_todo(db: Session, todo_id: int) -> Optional[models.Todo]:
    """
    切换待办事项的完成状态
    
    Args:
        db: 数据库会话
        todo_id: 待办事项 ID
    
    Returns:
        更新后的待办事项对象或 None
    """
    db_todo = get_todo_by_id(db, todo_id)
    if db_todo is None:
        return None
    
    db_todo.completed = not db_todo.completed
    db.commit()
    db.refresh(db_todo)
    return db_todo


def delete_todo(db: Session, todo_id: int) -> bool:
    """
    删除单个待办事项
    
    Args:
        db: 数据库会话
        todo_id: 待办事项 ID
    
    Returns:
        是否删除成功
    """
    db_todo = get_todo_by_id(db, todo_id)
    if db_todo is None:
        return False
    
    db.delete(db_todo)
    db.commit()
    return True


def delete_completed_todos(db: Session) -> int:
    """
    删除所有已完成的待办事项
    
    Args:
        db: 数据库会话
    
    Returns:
        删除的记录数
    """
    result = db.query(models.Todo).filter(models.Todo.completed == True).delete()
    db.commit()
    return result


def delete_all_todos(db: Session) -> int:
    """
    删除所有待办事项
    
    Args:
        db: 数据库会话
    
    Returns:
        删除的记录数
    """
    result = db.query(models.Todo).delete()
    db.commit()
    return result


