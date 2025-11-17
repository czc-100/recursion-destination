from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class PSREmailData(Base):
    __tablename__ = 'psr_email_data'

    id = Column(Integer, primary_key=True, autoincrement=True)
    email_address = Column(String(255), nullable=False)
    subject = Column(String(255), nullable=False)
    body = Column(String, nullable=False)
    sent_at = Column(DateTime, nullable=False)

    def __repr__(self):
        return f"<PSREmailData(id={self.id}, email_address={self.email_address}, subject={self.subject}, sent_at={self.sent_at})>"