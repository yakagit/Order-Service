from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.models.order import Order
from app.models.product import Product
from app.models.order_item import OrderItem
from app.schemas.order_item import OrderItemCreate
import logging

logger = logging.getLogger(__name__)

def add_product_to_order(db: Session, item: OrderItemCreate):
    try:
        # Проверка существования заказа
        order = db.query(Order).filter(Order.id == item.order_id).first()
        if not order:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Заказ не найден")

        # Проверка существования товара
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Товар не найден")

        # Проверка количества на складе
        if product.quantity < item.quantity:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Недостаточно товара на складе")

        # Проверка, есть ли товар в заказе
        order_item = db.query(OrderItem).filter(
            OrderItem.order_id == item.order_id,
            OrderItem.product_id == item.product_id
        ).first()

        if order_item:
            # Обновление количества товара, если существует
            order_item.quantity += item.quantity
        else:
            # Добавление товара
            order_item = OrderItem(
                order_id=item.order_id,
                product_id=item.product_id,
                quantity=item.quantity,
                unit_price=product.price
            )
            db.add(order_item)

        product.quantity -= item.quantity

        db.commit()
        db.refresh(order_item)

        return {
            "order_id": order_item.order_id,
            "product_id": order_item.product_id,
            "quantity": order_item.quantity,
            "unit_price": float(order_item.unit_price)
        }

    except HTTPException:
        db.rollback()
        raise
    except Exception as e:
        db.rollback()
        logger.exception(f"Неизвестная ошибка: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal Server Error")