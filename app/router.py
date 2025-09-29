from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.schemas.order_item import OrderItemCreate, OrderItemResponse
from app.services.order_service import add_product_to_order

router = APIRouter(prefix="/orders", tags=["orders"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add-product", response_model=OrderItemResponse,
             summary="Добавление товаров в заказ",
             description="Если товар уже есть в заказе, добавится количество. Если товара в заказе нет, он добавится. Проверка количества на складе.")
def add_product(item: OrderItemCreate, db: Session = Depends(get_db)):
    return add_product_to_order(db, item)