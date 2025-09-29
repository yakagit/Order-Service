from sqlalchemy import Column, BigInteger, Text, ForeignKey, Integer
from sqlalchemy.orm import relationship
from app.db import Base

class Category(Base):
    __tablename__ = "category"

    id = Column(BigInteger, primary_key=True, index=True)
    name = Column(Text, nullable=False)
    parent_id = Column(BigInteger, ForeignKey("category.id", ondelete="SET NULL"))

    parent = relationship("Category", remote_side=[id], backref="children")
    products = relationship("Product", back_populates="category", cascade="all, delete-orphan")

class CategoryClosure(Base):
    __tablename__ = "category_closure"

    ancestor_id = Column(BigInteger, ForeignKey("category.id", ondelete="CASCADE"), primary_key=True)
    descendant_id = Column(BigInteger, ForeignKey("category.id", ondelete="CASCADE"), primary_key=True)
    depth = Column(Integer, nullable=False)