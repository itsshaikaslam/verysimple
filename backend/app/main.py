from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base, get_db
from .models import BlogTask
from .worker import create_blog_task

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TaskRequest(BaseModel):
    text: str

@app.post("/generate")
def generate_blog_endpoint(request: TaskRequest, db: Session = Depends(get_db)):
    # Create task record
    db_task = BlogTask(input_text=request.text)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    # Trigger Celery task
    create_blog_task.delay(db_task.id, request.text)
    
    return {"task_id": db_task.id, "status": "PENDING"}

@app.get("/status/{task_id}")
def get_task_status(task_id: int, db: Session = Depends(get_db)):
    task = db.query(BlogTask).filter(BlogTask.id == task_id).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return {
        "task_id": task.id,
        "status": task.status,
        "result": task.output_text
    }
