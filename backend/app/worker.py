import os
from celery import Celery
from .database import SessionLocal
from .models import BlogTask
from .agent import generate_blog

CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0")
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/0")

celery = Celery("worker", broker=CELERY_BROKER_URL, backend=CELERY_RESULT_BACKEND)

@celery.task(name="create_blog_task")
def create_blog_task(task_id: int, input_text: str):
    db = SessionLocal()
    task = db.query(BlogTask).filter(BlogTask.id == task_id).first()
    
    if not task:
        db.close()
        return "Task not found"
    
    try:
        # Update status to PROCESSING
        task.status = "PROCESSING"
        db.commit()
        db.refresh(task)
        
        # Generate blog
        blog_content = generate_blog(input_text)
        
        # Update task with result
        task.output_text = blog_content
        task.status = "COMPLETED"
        db.commit()
        db.refresh(task)
        
    except Exception as e:
        task.status = "FAILED"
        task.output_text = str(e)
        db.commit()
        db.refresh(task)
    finally:
        status = task.status
        db.close()
    
    return status
