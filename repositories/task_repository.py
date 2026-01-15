from sqlalchemy.orm import Session
from models.task import Task
from typing import List, Optional

class TaskRepository:
    """Repository pattern for Task database operations"""
    
    def __init__(self, db: Session):
        """Initialize with database session"""
        self.db = db
    
    def create_task(self, title: str, description: str, due_date: str, priority: str, status: str) -> Task:
        """Create a new task in database"""
        new_task = Task(
            title=title,
            description=description,
            due_date=due_date,
            priority=priority,
            status=status
        )
        self.db.add(new_task)
        self.db.commit()
        self.db.refresh(new_task)
        return new_task
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """Get task by ID"""
        return self.db.query(Task).filter(Task.task_id == task_id).first()
    
    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self.db.query(Task).all()
    
    def get_tasks_by_status(self, status: str) -> List[Task]:
        """Get tasks filtered by status"""
        return self.db.query(Task).filter(Task.status == status).all()
    
    def update_task(self, task_id: int, title: str, description: str, due_date: str, priority: str, status: str) -> Optional[Task]:
        """Update task details"""
        task = self.get_task_by_id(task_id)
        if task:
            task.title = title
            task.description = description
            task.due_date = due_date
            task.priority = priority
            task.status = status
            self.db.commit()
            self.db.refresh(task)
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID"""
        task = self.get_task_by_id(task_id)
        if task:
            self.db.delete(task)
            self.db.commit()
            return True
        return False
    
    def update_task_status(self, task_id: int, status: str) -> Optional[Task]:
        """Update only task status"""
        task = self.get_task_by_id(task_id)
        if task:
            task.status = status
            self.db.commit()
            self.db.refresh(task)
        return task