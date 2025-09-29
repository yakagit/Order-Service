from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.schemas.order_item import OrderItemCreate, OrderItemResponse
from app.services.order_service import add_product_to_order

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/orders/add-product", response_model=OrderItemResponse)
def add_product(item: OrderItemCreate, db: Session = Depends(get_db)):
    return add_product_to_order(db, item)
