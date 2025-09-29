from sqlalchemy import Column, BigInteger, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Base

class OrderItem(Base):
    __tablename__ = "order_item"

    order_id = Column(BigInteger, ForeignKey("order.id", ondelete="CASCADE"), primary_key=True)
    product_id = Column(BigInteger, ForeignKey("product.id", ondelete="RESTRICT"), primary_key=True)
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(12, 2), nullable=False)

    order = relationship("Order", back_populates="items")
    product = relationship("Product", back_populates="order_items")