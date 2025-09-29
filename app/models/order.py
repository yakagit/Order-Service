from sqlalchemy import Column, BigInteger, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from app.db import Base

class Order(Base):
    __tablename__ = "order"

    id = Column(BigInteger, primary_key=True, index=True)
    customer_id = Column(BigInteger, ForeignKey("customer.id", ondelete="CASCADE"), nullable=False)
    order_date = Column(DateTime(timezone=True), server_default=func.now())

    customer = relationship("Customer", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")