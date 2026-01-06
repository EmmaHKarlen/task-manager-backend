from sqlalchemy import Column, Integer, String, DateTime, Enum as SQLEnum
from database import Base
from models.enums import TaskStatus
from datetime import datetime

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, index=True, nullable=False)
    assignee_id = Column(Integer, index=True, nullable=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, index=True, nullable=True)
    status = Column(SQLEnum(TaskStatus), nullable=False, default=TaskStatus.PENDING)
    created_at = Column(DateTime, default=datetime.now, nullable=False)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now, nullable=False)
    due_date = Column(DateTime, nullable=True)


