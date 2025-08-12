from sqlalchemy.orm import Session
from app.db.models import Task 
from app.schemas.task import TaskCreate, TaskUpdate, TaskOut 


def create_task(db:Session, task:TaskCreate, user_id:int):
    new_task = Task(**task.dict(), user_id=user_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task


def get_task(db:Session, task_id:int, user_id:int):
    return db.query(Task).filter(Task.id == task_id, Task.user_id == user_id).first()



def get_tasks(db:Session, user_id:int):
    return db.query(Task).filter(Task.user_id == user_id).all() 


def update_task(db:Session, task_id:int, task_data:TaskUpdate, user_id:int):
    task = get_task(db, task_id, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    if task_data.title is not None:
        task.title = task_data.title
    if task_data.description is not None:
        task.description = task_data.description
    if task_data.completed is not None:
        task.completed = task_data.completed
    db.add(task)
    db.commit()
    db.refresh(task)
    return task
    
def delete_task(db:Session, task_id:int, user_id:int):
    task = get_task(db, task_id, user_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return task
