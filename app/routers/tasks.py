from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/tasks",tags=["Tasks"])

@router.get("/", response_model=List[schemas.TaskRead])
def list_tasks(
    skip: int= Query(0,ge=0),
    limit: int = Query(50,ge=1,le=200),
    db:Session = Depends(get_db)
):
    return crud.get_tasks(db,skip=skip,limit=limit)

@router.post("/",response_model=schemas.TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(task_in: schemas.TaskCreate,db:Session= Depends(get_db)):
    return crud.create_task(db,task_in)

@router.get("/{task_id}",response_model=schemas.TaskRead)
def get_task(task_id:int, db:Session= Depends(get_db)):
    task = crud.get_task(db,task_id)
    if not task:
        raise HTTPException(status_code=404,detail="Task not found")
    return task

@router.put("/{task_id}",response_model=schemas.TaskRead)
def put_task(task_id: int, task_in:schemas.TaskUpdate , db: Session = Depends(get_db)):
    task = crud.get_task(db,task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return crud.update_task(db, task, task_in)

@router.patch("/{task_id}",response_model=schemas.TaskRead)
def patch_task(task_id:int, task_in:schemas.TaskUpdate, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code= 404, detail="Task not found")
    return crud.update_task(db,task,task_in)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id:int, db: Session= Depends(get_db)):
    task = crud.get_tasks(db,task_id)
    if not task:
        raise HTTPException(status_code=404,detail="Task not Found")
    crud.delete_task(db,db_task=task)
    return None

@router.post("/{task_id}/toggle",response_model=schemas.TaskRead)
def toggle_task(task_id:int, db:Session= Depends(get_db)):
    task = crud.get_task(db,task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    task.is_completed = not task.is_completed
    db.add(task)
    db.commit()
    db.refresh(task)
    return task