"""Pydantic 数据模式定义"""
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Any


class TodoBase(BaseModel):
    """Todo 基础模式"""
    title: str = Field(..., min_length=1, max_length=255, description="待办事项标题")


class TodoCreate(TodoBase):
    """创建 Todo 的请求模式"""
    pass


class TodoUpdate(BaseModel):
    """更新 Todo 的请求模式"""
    title: Optional[str] = Field(None, min_length=1, max_length=255, description="待办事项标题")
    completed: Optional[bool] = Field(None, description="完成状态")


class TodoResponse(TodoBase):
    """Todo 响应模式"""
    id: int
    completed: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True  # Pydantic v2 使用 from_attributes 替代 orm_mode


class ApiResponse(BaseModel):
    """统一 API 响应格式"""
    code: int = Field(..., description="状态码")
    message: str = Field(..., description="响应消息")
    data: Optional[Any] = Field(None, description="响应数据")


class DeleteResponse(BaseModel):
    """删除操作响应数据"""
    deleted_count: int = Field(..., description="删除的记录数")


