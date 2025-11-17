from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Boolean, Numeric, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Branch(Base):
    __tablename__ = 'branches'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    job_rate = Column(Numeric, nullable=False)

class JobNote(Base):
    __tablename__ = 'job_notes'

    id = Column(Integer, primary_key=True, autoincrement=True)
    job_id = Column(Integer, ForeignKey('jobs.id'), nullable=False)
    note_content = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    deferral_items = relationship("DeferralItem", back_populates="related_job_note")

    def __repr__(self):
        return f"<JobNote(job_id={self.job_id}, content={self.note_content})>"

class DeferralItem(Base):
    __tablename__ = 'deferral_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    item_type = Column(String, nullable=False)
    status = Column(String, nullable=False)
    related_job_note_id = Column(Integer, ForeignKey('job_notes.id'))

    related_job_note = relationship("JobNote", back_populates="deferral_items")

class Fund(Base):
    __tablename__ = 'funds'

    id = Column(Integer, primary_key=True, autoincrement=True)
    client_id = Column(Integer, ForeignKey('clients.id'), nullable=False)
    invoice_id = Column(Integer, ForeignKey('invoices.id'), nullable=False)
    amount = Column(Numeric, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def validate_amount(self):
        if self.amount <= 0:
            raise ValueError("Amount must be a positive decimal number.")

class Supplier(Base):
    __tablename__ = 'suppliers'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    category = Column(String, nullable=False)
    location = Column(String, nullable=False)
    archived = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    def generate_unique_code(self):
        # Logic to generate a unique supplier code
        pass

    def track_category_change(self, new_category):
        # Logic to track category changes
        pass

class Note(Base):
    __tablename__ = 'notes'

    id = Column(Integer, primary_key=True, autoincrement=True)
    note_type = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def validate_note_type(self):
        if self.note_type not in ['task', 'billing']:
            raise ValueError("note_type must be either 'task' or 'billing'.")

class ApiKey(Base):
    __tablename__ = 'api_keys'

    id = Column(Integer, primary_key=True, autoincrement=True)
    key = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    access_level = Column(String, nullable=False)
    status = Column(String, nullable=False)

    KEY_STATUS_ACTIVE = "active"
    KEY_STATUS_SUSPENDED = "suspended"

    def generate_unique_key(self):
        # Logic to generate a unique API key
        pass

class Client(Base):
    __tablename__ = 'clients'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False, unique=True)
    email = Column(String, nullable=False, unique=True)
    is_active = Column(Boolean, default=True)

    def __str__(self):
        return self.name

class PurchaseOrder(Base):
    __tablename__ = 'purchase_orders'

    id = Column(Integer, primary_key=True, autoincrement=True)
    status = Column(String, nullable=False)
    data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def update_status(self, new_status):
        self.status = new_status

class Expense(Base):
    __tablename__ = 'expenses'

    id = Column(Integer, primary_key=True, autoincrement=True)
    amount = Column(Numeric, nullable=False)
    description = Column(Text, nullable=False)
    invoiced_status = Column(String, nullable=False)
    project_id = Column(Integer, ForeignKey('projects.id'), nullable=False)
    supplier_id = Column(Integer, ForeignKey('suppliers.id'), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ExpenseItem(Base):
    __tablename__ = 'expense_items'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    cost = Column(Numeric, nullable=False)