from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime

Base = declarative_base()

class JobExpense(Base):
    __tablename__ = 'job_expenses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    job_id = Column(Integer, nullable=False)
    description = Column(String(255), nullable=False)
    amount = Column(Float, nullable=False)
    date_incurred = Column(DateTime, default=datetime.utcnow)
    is_archived = Column(Boolean, default=False)

    def __repr__(self):
        return f"<JobExpense(id={self.id}, job_id={self.job_id}, description='{self.description}', amount={self.amount}, date_incurred={self.date_incurred}, is_archived={self.is_archived})>"