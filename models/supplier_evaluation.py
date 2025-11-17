from sqlalchemy import Column, Integer, String, Date, Enum
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from enum import Enum as PyEnum

Base = declarative_base()

class EvaluationStatus(PyEnum):
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELED = "canceled"

class SupplierEvaluation(Base):
    __tablename__ = 'supplier_evaluations'

    id = Column(Integer, primary_key=True, autoincrement=True)
    supplier_id = Column(Integer, nullable=False)
    evaluation_date = Column(Date, nullable=False)
    status = Column(Enum(EvaluationStatus), nullable=False)
    comments = Column(String, nullable=True)

    supplier = relationship("Supplier", back_populates="evaluations")