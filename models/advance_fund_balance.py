from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class AdvanceFundBalance(Base):
    __tablename__ = 'advance_fund_balances'

    id = Column(Integer, primary_key=True, autoincrement=True)
    fund_name = Column(String, nullable=False)
    balance = Column(Float, nullable=False)
    currency = Column(String, nullable=False)
    last_updated = Column(DateTime, nullable=False)

    def __repr__(self):
        return f"<AdvanceFundBalance(fund_name={self.fund_name}, balance={self.balance}, currency={self.currency}, last_updated={self.last_updated})>"