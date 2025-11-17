from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class JobContract(Base):
    __tablename__ = 'job_contracts'

    id = Column(Integer, primary_key=True, index=True)
    job_title = Column(String, nullable=False)
    employee_name = Column(String, nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=True)
    salary = Column(Integer, nullable=False)
    department_id = Column(Integer, ForeignKey('departments.id'))

    department = relationship("Department", back_populates="job_contracts")