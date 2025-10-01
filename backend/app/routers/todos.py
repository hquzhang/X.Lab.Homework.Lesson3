"""待办事项路由"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from .. import crud, schemas
from ..database import get_db

router = APIRouter(
    prefix="/api/v1/todos",
    tags=["todos"]
)


@router.get("", response_model=dict)
async def get_todos(
    status: Optional[str] = Query(None, description="过滤条件: all, active, completed"),
    db: Session = Depends(get_db)
):
    """获取所有待办事项（支持过滤）"""
    todos = crud.get_todos(db, status=status)
    return {
        "code": 200,
        "message": "success",
        "data": [schemas.TodoResponse.model_validate(todo) for todo in todos]
    }


@router.post("", response_model=dict, status_code=201)
async def create_todo(
    todo: schemas.TodoCreate,
    db: Session = Depends(get_db)
):
    """创建新的待办事项"""
    db_todo = crud.create_todo(db, todo)
    return {
        "code": 201,
        "message": "创建成功",
        "data": schemas.TodoResponse.model_validate(db_todo)
    }


@router.delete("/completed", response_model=dict)
async def delete_completed_todos(
    db: Session = Depends(get_db)
):
    """清除所有已完成的待办事项"""
    count = crud.delete_completed_todos(db)
    return {
        "code": 200,
        "message": f"已清除 {count} 个已完成的待办事项",
        "data": {"deleted_count": count}
    }


@router.delete("/all", response_model=dict)
async def delete_all_todos(
    db: Session = Depends(get_db)
):
    """清除所有待办事项"""
    count = crud.delete_all_todos(db)
    return {
        "code": 200,
        "message": "已清除所有待办事项",
        "data": {"deleted_count": count}
    }


@router.get("/{todo_id}", response_model=dict)
async def get_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    """获取单个待办事项"""
    db_todo = crud.get_todo_by_id(db, todo_id)
    if db_todo is None:
        raise HTTPException(
            status_code=404,
            detail={"code": 404, "message": "待办事项不存在", "data": None}
        )
    return {
        "code": 200,
        "message": "success",
        "data": schemas.TodoResponse.model_validate(db_todo)
    }


@router.put("/{todo_id}", response_model=dict)
async def update_todo(
    todo_id: int,
    todo: schemas.TodoUpdate,
    db: Session = Depends(get_db)
):
    """更新待办事项"""
    db_todo = crud.update_todo(db, todo_id, todo)
    if db_todo is None:
        raise HTTPException(
            status_code=404,
            detail={"code": 404, "message": "待办事项不存在", "data": None}
        )
    return {
        "code": 200,
        "message": "更新成功",
        "data": schemas.TodoResponse.model_validate(db_todo)
    }


@router.patch("/{todo_id}/toggle", response_model=dict)
async def toggle_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    """切换待办事项完成状态"""
    db_todo = crud.toggle_todo(db, todo_id)
    if db_todo is None:
        raise HTTPException(
            status_code=404,
            detail={"code": 404, "message": "待办事项不存在", "data": None}
        )
    return {
        "code": 200,
        "message": "状态已更新",
        "data": schemas.TodoResponse.model_validate(db_todo)
    }


@router.delete("/{todo_id}", response_model=dict)
async def delete_todo(
    todo_id: int,
    db: Session = Depends(get_db)
):
    """删除单个待办事项"""
    success = crud.delete_todo(db, todo_id)
    if not success:
        raise HTTPException(
            status_code=404,
            detail={"code": 404, "message": "待办事项不存在", "data": None}
        )
    return {
        "code": 200,
        "message": "删除成功",
        "data": None
    }
