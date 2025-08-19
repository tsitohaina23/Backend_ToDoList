#import datetime

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, func
from sqlalchemy.orm import Mapped, mapped_column
from .database import Base
from datetime import datetime

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer,primary_key=True,index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text,nullable=True)
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False,index=True)
    priority: Mapped[int] = mapped_column(Integer,default=0,nullable=False) # 0=Low, 1=Medium, 2=High
    due_date: Mapped["datetime | None"] = mapped_column(DateTime(timezone=True), nullable=True)
    create_at: Mapped["datetime"] = mapped_column(DateTime(timezone=True),server_default=func.now(), nullable=False)
    update_at: Mapped["datetime"] = mapped_column(DateTime(timezone=True),server_default=func.now(),onupdate= func.now(), nullable=False)
