from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.task import TaskCreate, TaskUpdate, TaskOut 
from app.services import task_service 
from app.db.session import get_db
from app.core.security import get_current_user
from app.db.models.user import User

router = APIRouter()

@router.post('/create', response_model=TaskOut)
def create_task(task:TaskCreate,db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return task_service.create_task(db, task, current_user.id)

@router.get('/all', response_model=list[TaskOut])
def get_tasks(db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return task_service.get_tasks(db, current_user.id)

@router.get('/{task_id}', response_model=TaskOut)
def get_task(task_id:int,db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return task_service.get_task(db, task_id, current_user.id)

@router.put('/{task_id}', response_model=TaskOut)
def update_task(task_id:int, task_data:TaskUpdate, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return task_service.update_task(db, task_id, task_data, current_user.id) 

@router.delete('/{task_id}', response_model=TaskOut)
def delete_task(task_id:int, db:Session = Depends(get_db), current_user:User = Depends(get_current_user)):
    return task_service.delete_task(db, task_id, current_user.id)
