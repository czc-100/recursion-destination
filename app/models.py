from sqlalchemy import Column, Integer, String, ForeignKey, Time
from sqlalchemy.orm import relationship
from database import Base

class TimeEntry(Base):
    __tablename__ = 'time_entries'

    id = Column(Integer, primary_key=True, index=True)
    worker_id = Column(Integer, ForeignKey('workers.id'), nullable=False)
    date = Column(String, nullable=False)
    task_id = Column(Integer, ForeignKey('tasks.id'), nullable=False)
    duration = Column(Time, nullable=False)
    status = Column(String, nullable=False)

    worker = relationship("Worker", back_populates="time_entries")
    task = relationship("Task", back_populates="time_entries")

class Task(Base):
    __tablename__ = 'tasks'

    id = Column(Integer, primary_key=True, index=True)
    worker_id = Column(Integer, ForeignKey('workers.id'), nullable=False)
    status = Column(String, nullable=False)

    time_entries = relationship("TimeEntry", back_populates="task")