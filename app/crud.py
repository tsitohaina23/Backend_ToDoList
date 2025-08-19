from sqlalchemy.orm import Session
from typing import Sequence, Optional
from . import models, schemas

def get_task(db:Session, task_id:int)->Optional[models.Task]:
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def get_tasks(db:Session, skip:int=0, limit:int =50)-> Sequence[models.Task]:
    return(
        db.query(models.Task)
        .order_by(models.Task.create_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

def create_task(db:Session, task_in: schemas.TaskCreate)->models.Task:
    task = models.Task(
        title= task_in.title,
        description=task_in.description,
        is_completed= bool(task_in.is_completed or False),
        priority = task_in.priority or 0,
        due_date = task_in.due_date
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

def update_task(db:Session, db_task: models.Task,task_in: schemas.TaskUpdate)->models.Task:
    for field, value in task_in.model_dump(exclude_unset=True).items():
        setattr(db_task,field, value)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db: Session, db_task: models.Task)->None:
    db.delete(db_task)
    db.commit()