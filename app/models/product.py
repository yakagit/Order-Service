from sqlalchemy import Column, BigInteger, Text, Integer, Numeric, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Base

class Product(Base):
    __tablename__ = "product"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(Text, nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Numeric(12, 2), nullable=False)
    category_id = Column(BigInteger, ForeignKey("category.id", ondelete="SET NULL"))

    category = relationship("Category", back_populates="products")
    order_items = relationship("OrderItem", back_populates="product", cascade="all, delete-orphan")