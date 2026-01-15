from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from core.database import get_db, engine
from models.task import Task
from schemas.task_schema import TaskCreate, TaskResponse, TaskUpdate
from services.task_service import TaskService
from core.database import Base

# Create tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="Task Management System",
    description="API for managing tasks with PostgreSQL",
    version="1.0.0"
)

# ====================== HOME ROUTES ======================

@app.get("/", tags=["Home"])
async def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to Task Management System API!",
        "version": "1.0.0"
    }

# ====================== TASK CREATION ======================

@app.post("/tasks/", response_model=TaskResponse, tags=["Tasks"])
async def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    """Create a new task"""
    service = TaskService(db)
    new_task = service.create_new_task(
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        priority=task.priority,
        status=task.status
    )
    return TaskResponse(
        task_id=new_task.task_id,
        title=new_task.title,
        description=new_task.description,
        due_date=new_task.due_date,
        priority=new_task.priority,
        status=new_task.status,
        created_at=new_task.created_at
    )

# ====================== TASK RETRIEVAL ======================

@app.get("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
async def get_task(task_id: int, db: Session = Depends(get_db)):
    """Get a task by ID"""
    service = TaskService(db)
    task = service.fetch_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskResponse(
        task_id=task.task_id,
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        priority=task.priority,
        status=task.status,
        created_at=task.created_at
    )

@app.get("/tasks/", response_model=list[TaskResponse], tags=["Tasks"])
async def get_all_tasks(db: Session = Depends(get_db)):
    """Get all tasks"""
    service = TaskService(db)
    tasks = service.fetch_all_tasks()
    return [
        TaskResponse(
            task_id=task.task_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            priority=task.priority,
            status=task.status,
            created_at=task.created_at
        ) for task in tasks
    ]

# ====================== TASK FILTERING ======================

@app.get("/tasks/status/pending", response_model=list[TaskResponse], tags=["Tasks"])
async def get_pending_tasks(db: Session = Depends(get_db)):
    """Get all pending tasks"""
    service = TaskService(db)
    tasks = service.fetch_pending_tasks()
    return [
        TaskResponse(
            task_id=task.task_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            priority=task.priority,
            status=task.status,
            created_at=task.created_at
        ) for task in tasks
    ]

@app.get("/tasks/status/in-progress", response_model=list[TaskResponse], tags=["Tasks"])
async def get_in_progress_tasks(db: Session = Depends(get_db)):
    """Get all in-progress tasks"""
    service = TaskService(db)
    tasks = service.fetch_in_progress_tasks()
    return [
        TaskResponse(
            task_id=task.task_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            priority=task.priority,
            status=task.status,
            created_at=task.created_at
        ) for task in tasks
    ]

@app.get("/tasks/status/completed", response_model=list[TaskResponse], tags=["Tasks"])
async def get_completed_tasks(db: Session = Depends(get_db)):
    """Get all completed tasks"""
    service = TaskService(db)
    tasks = service.fetch_completed_tasks()
    return [
        TaskResponse(
            task_id=task.task_id,
            title=task.title,
            description=task.description,
            due_date=task.due_date,
            priority=task.priority,
            status=task.status,
            created_at=task.created_at
        ) for task in tasks
    ]

# ====================== TASK UPDATES ======================

@app.put("/tasks/{task_id}", response_model=TaskResponse, tags=["Tasks"])
async def update_task(task_id: int, task: TaskUpdate, db: Session = Depends(get_db)):
    """Update a task by ID"""
    service = TaskService(db)
    updated_task = service.update_task_details(
        task_id=task_id,
        title=task.title,
        description=task.description,
        due_date=task.due_date,
        priority=task.priority,
        status=task.status
    )
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found")
    return TaskResponse(
        task_id=updated_task.task_id,
        title=updated_task.title,
        description=updated_task.description,
        due_date=updated_task.due_date,
        priority=updated_task.priority,
        status=updated_task.status,
        created_at=updated_task.created_at
    )

@app.put("/tasks/{task_id}/move-to-progress", tags=["Tasks"])
async def move_task_to_progress(task_id: int, db: Session = Depends(get_db)):
    """Move a task to In Progress status"""
    service = TaskService(db)
    task = service.move_to_progress(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task ID {task_id} moved to In Progress"}

@app.put("/tasks/{task_id}/move-to-completed", tags=["Tasks"])
async def move_task_to_completed(task_id: int, db: Session = Depends(get_db)):
    """Move a task to Completed status"""
    service = TaskService(db)
    task = service.move_to_completed(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task ID {task_id} moved to Completed"}

@app.put("/tasks/{task_id}/move-to-pending", tags=["Tasks"])
async def move_task_to_pending(task_id: int, db: Session = Depends(get_db)):
    """Move a task to Pending status"""
    service = TaskService(db)
    task = service.move_to_pending(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task ID {task_id} moved to Pending"}

# ====================== TASK DELETION ======================

@app.delete("/tasks/{task_id}", tags=["Tasks"])
async def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task by ID"""
    service = TaskService(db)
    success = service.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": f"Task ID {task_id} deleted successfully"}

# ====================== ERROR HANDLERS ======================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Handle HTTP exceptions"""
    return {
        "error": True,
        "status_code": exc.status_code,
        "detail": exc.detail
    }