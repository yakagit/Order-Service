# API Магазина

## Обзор
Это сервис REST API для добавления товаров в заказы, построенный на FastAPI и SQLAlchemy, подключённый к базе данных PostgreSQL. Он обрабатывает добавление товара в существующий заказ, обновление количества, если товар уже есть в заказе, и проверку наличия на складе.

## Документация и SQL-запросы
- **Схема базы данных**: Визуальное представление структуры БД находится в [docs/db_schema.png](docs/db_schema.png).
- **SQL-запросы из ТЗ**: Запросы для анализа данных (сумма по клиентам, дочерние категории, топ-5 товаров) находятся в [sql/tz_queries.sql](sql/tz_queries.sql).
- **Схема БД**: SQL-скрипт для создания таблиц — [sql/schema.sql](sql/schema.sql).
- **Тестовые данные**: Данные для тестирования API — [sql/seed.sql](sql/seed.sql).

## Настройка
1. Убедитесь, что установлены Docker и Docker Compose.

2. Создайте файл .env на основе .env.example:
    Отредактируйте .env, указав свои значения для POSTGRES_USER, POSTGRES_PASSWORD, POSTGRES_DB. Это обязательно для безопасного подключения к БД — дефолтные значения в коде отсутствуют.
    Те же данные необходимо указать в [Конфигурации БД](app/db.py).

3. Соберите и запустите контейнеры:
   ```bash
   docker-compose up -d --build
   ```
   
4. Заполните базу данных, если нужно:
   ```bash
   type seed.sql | docker-compose exec -T db psql -U shop_admin -d shop_db
   ```
5. API доступен по адресу `http://localhost:8000`. Проверьте документацию по адресу `http://localhost:8000/docs`.

6. Запуск и просмотр логов:
   ```bash
   docker-compose logs -f web
   ```

## Использование
- **POST** `/orders/add-product`
  - **Тело**: `{"order_id": 1, "product_id": 1, "quantity": 5}`
  - Добавляет/обновляет товар в заказе, если на складе достаточно товара.

## Тестирование API
Ниже приведены примеры POST-запросов и ожидаемые ответы для тестирования эндпоинта `/orders/add-product` с помощью инструментов вроде Postman или curl. Эти примеры покрывают ключевые сценарии, включая успешные операции и случаи ошибок.

### 1. Добавление товара в существующий заказ
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 1,
    "product_id": 1,
    "quantity": 5
}
```

**Ожидаемый ответ**:
```json
{
    "order_id": 1,
    "product_id": 1,
    "quantity": 5,
    "unit_price": 10000.0
}
```
**Статус**: 200 OK  
**Примечание**: Предполагается, что `order_id=1` существует в таблице `order`, `product_id=1` существует в таблице `product` с достаточным запасом (`quantity >= 5`) и ценой товара 10000.0.

### 2. Добавление дополнительного количества существующего товара
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 1,
    "product_id": 1,
    "quantity": 3
}
```

**Ожидаемый ответ**:
```json
{
    "order_id": 1,
    "product_id": 1,
    "quantity": 8,
    "unit_price": 10000.0
}
```
**Статус**: 200 OK  
**Примечание**: Если товар уже есть в заказе (например, с `quantity=5`), количество обновляется (5 + 3 = 8). Убедитесь, что на складе достаточно товара в таблице `product`.

### 3. Несуществующий заказ
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 9999,
    "product_id": 1,
    "quantity": 1
}
```

**Ожидаемый ответ**:
```json
{
    "detail": "Заказ не найден"
}
```
**Статус**: 404 Not Found  
**Примечание**: Срабатывает, когда `order_id` не существует в таблице `order`.

### 4. Несуществующий товар
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 1,
    "product_id": 9999,
    "quantity": 1
}
```

**Ожидаемый ответ**:
```json
{
    "detail": "Товар не найден"
}
```
**Статус**: 404 Not Found  
**Примечание**: Срабатывает, когда `product_id` не существует в таблице `product`.

### 5. Недостаточно товара на складе
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 1,
    "product_id": 1,
    "quantity": 1000
}
```

**Ожидаемый ответ**:
```json
{
    "detail": "Недостаточно товара на складе"
}
```
**Статус**: 400 Bad Request  
**Примечание**: Срабатывает, когда запрошенное количество превышает доступный запас в таблице `product`.

### 6. Некорректное количество (отрицательное)
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 1,
    "product_id": 1,
    "quantity": -5
}
```

**Ожидаемый ответ**:
```json
{
    "detail": [
        {
            "type": "greater_than",
            "loc": ["body", "quantity"],
            "msg": "Input should be greater than 0",
            "input": -5,
            "ctx": {
                "gt": 0
            }
        }
    ]
}
```
**Статус**: 422 Unprocessable Entity  
**Примечание**: Валидация Pydantic отклоняет отрицательные или нулевые количества из-за `Field(..., gt=0)` в схеме.

### 7. Отсутствующее поле количества
**Запрос**:
```json
POST http://localhost:8000/orders/add-product
Content-Type: application/json

{
    "order_id": 1,
    "product_id": 1
}
```

**Ожидаемый ответ**:
```json
{
    "detail": [
        {
            "type": "missing",
            "loc": ["body", "quantity"],
            "msg": "Field required",
            "input": {
                "order_id": 1,
                "product_id": 1
            }
        }
    ]
}
```
**Статус**: 422 Unprocessable Entity  
**Примечание**: Pydantic требует наличия поля `quantity` в теле запроса.
