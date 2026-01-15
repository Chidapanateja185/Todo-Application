from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class TaskBase(BaseModel):
    """Base schema for task fields"""
    title: str
    description: Optional[str] = None
    due_date: Optional[str] = None
    priority: str
    status: str = "Not Started"

class TaskCreate(TaskBase):
    """Schema for creating a new task"""
    pass

class TaskUpdate(TaskBase):
    """Schema for updating a task"""
    pass

class TaskResponse(TaskBase):
    """Schema for task response"""
    task_id: int
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True