from sqlalchemy import Column, Integer, String, DateTime
from core.database import Base
from datetime import datetime

class Task(Base):
    """SQLAlchemy Task model for database table"""
    
    __tablename__ = "tasks"
    
    task_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False)
    description = Column(String(500), nullable=True)
    due_date = Column(String(50), nullable=True)
    priority = Column(String(50), nullable=False)
    status = Column(String(50), default="Not Started")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __str__(self):
        return f"ID: {self.task_id}, Title: {self.title}, Description: {self.description}, Due Date: {self.due_date}, Priority: {self.priority}, Status: {self.status}"
    
    def __repr__(self):
        return f"<Task(task_id={self.task_id}, title={self.title}, status={self.status})>"