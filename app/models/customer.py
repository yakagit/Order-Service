from sqlalchemy import Column, BigInteger, Text
from sqlalchemy.orm import relationship
from app.db import Base

class Customer(Base):
    __tablename__ = "customer"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(Text, nullable=False)
    address = Column(Text)

    orders = relationship("Order", back_populates="customer", cascade="all, delete-orphan")