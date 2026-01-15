from sqlalchemy.orm import Session
from repositories.task_repository import TaskRepository
from typing import List, Optional
from models.task import Task

class TaskService:
    """Business logic for task management"""
    
    def __init__(self, db: Session):
        """Initialize with database session"""
        self.repository = TaskRepository(db)
    
    def create_new_task(self, title: str, description: str, due_date: str, priority: str, status: str = "Pending") -> Task:
        """Create a new task"""
        return self.repository.create_task(
            title=title,
            description=description,
            due_date=due_date,
            priority=priority,
            status=status
        )
    
    def fetch_task(self, task_id: int) -> Optional[Task]:
        """Fetch task by ID"""
        return self.repository.get_task_by_id(task_id)
    
    def fetch_all_tasks(self) -> List[Task]:
        """Fetch all tasks"""
        return self.repository.get_all_tasks()
    
    def fetch_pending_tasks(self) -> List[Task]:
        """Fetch all pending tasks"""
        return self.repository.get_tasks_by_status("Pending")
    
    def fetch_in_progress_tasks(self) -> List[Task]:
        """Fetch all in-progress tasks"""
        return self.repository.get_tasks_by_status("In Progress")
    
    def fetch_completed_tasks(self) -> List[Task]:
        """Fetch all completed tasks"""
        return self.repository.get_tasks_by_status("Completed")
    
    def update_task_details(self, task_id: int, title: str, description: str, due_date: str, priority: str, status: str) -> Optional[Task]:
        """Update task details"""
        return self.repository.update_task(
            task_id=task_id,
            title=title,
            description=description,
            due_date=due_date,
            priority=priority,
            status=status
        )
    
    def delete_task(self, task_id: int) -> bool:
        """Delete task by ID"""
        return self.repository.delete_task(task_id)
    
    def move_to_progress(self, task_id: int) -> Optional[Task]:
        """Move task status to In Progress"""
        return self.repository.update_task_status(task_id, "In Progress")
    
    def move_to_completed(self, task_id: int) -> Optional[Task]:
        """Move task status to Completed"""
        return self.repository.update_task_status(task_id, "Completed")
    
    def move_to_pending(self, task_id: int) -> Optional[Task]:
        """Move task status to Pending"""
        return self.repository.update_task_status(task_id, "Pending")