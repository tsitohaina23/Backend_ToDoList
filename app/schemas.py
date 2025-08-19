from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class TaskBase(BaseModel):
    title: str = Field(...,min_length=1, max_length=200, description="Titre de la tâche")
    description: Optional[str] = Field(None,description="Détails de la tâche")
    is_completed: Optional[bool] = Field(False, description="Statut de complétion")
    priority: Optional[int] = Field(0,ge=0,le=2,description="0=low, 1=medium, 2=high")
    due_date: Optional[datetime]= None

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = Field(None,min_length=1, max_length=200)
    description: Optional[str] = None
    is_completed: Optional[bool] = None
    priority: Optional[int] = Field(None, ge=0, le=2)
    due_date: Optional[datetime]= None

class TaskRead(TaskBase):
    id:int
    create_at: datetime
    update_at: datetime
    model_config = ConfigDict(from_attributes=True)
     