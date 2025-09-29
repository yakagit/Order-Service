from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db import engine, Base
import app.models.category
import app.models.customer
import app.models.order_item
import app.models.order
import app.models.product
from app.router import router
import logging

logging.basicConfig(level=logging.DEBUG)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Создание таблиц в БД при первом запуске (согласно моделям)
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(
    title="Order Service",
    description="REST API сервис для добавления товаров в заказ.",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(router)