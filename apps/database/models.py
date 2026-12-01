from sqlalchemy import Column, ForeignKey, Float, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from apps.database.base import Base


# ## Customer Table


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    phone = Column(String(15), unique=True)


# ## Account Table


class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    account_number = Column(String(20), unique=True, nullable=False)
    account_type = Column(String(50))
    balance = Column(Float, default=0.0)

    customer_id = Column(Integer, ForeignKey("customers.id"))

    customer = relationship("Customer", backref="accounts")


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    transaction_type = Column(String(50))
    amount = Column(Float, nullable=False)
    description = Column(String(255))
    transaction_date = Column(DateTime, default=datetime.utcnow)

    account_id = Column(Integer, ForeignKey("accounts.id"))