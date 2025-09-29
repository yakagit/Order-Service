-- Добавляем корневую категорию
INSERT INTO category (name) VALUES ('Электроника') RETURNING id;

-- Добавляем запись в category_closure для корневой категории (depth=0)
INSERT INTO category_closure (ancestor_id, descendant_id, depth)
SELECT id, id, 0
FROM category
WHERE name = 'Электроника';

-- Добавляем подкатегорию 1-го уровня
INSERT INTO category (name, parent_id)
SELECT 'Смартфоны', id
FROM category
WHERE name = 'Электроника'
RETURNING id;

-- Обновляем category_closure для Смартфонов
INSERT INTO category_closure (ancestor_id, descendant_id, depth)
SELECT ancestor_id, c.id, depth + 1
FROM category_closure cc
JOIN category c ON c.name = 'Смартфоны'
WHERE cc.descendant_id = c.parent_id
UNION ALL
SELECT c.id, c.id, 0
FROM category c
WHERE c.name = 'Смартфоны';

-- Добавляем подкатегорию 2-го уровня
INSERT INTO category (name, parent_id)
SELECT 'Флагманские модели', id
FROM category
WHERE name = 'Смартфоны'
RETURNING id;

-- Обновляем category_closure для Флагманских моделей
INSERT INTO category_closure (ancestor_id, descendant_id, depth)
SELECT ancestor_id, c.id, depth + 1
FROM category_closure cc
JOIN category c ON c.name = 'Флагманские модели'
WHERE cc.descendant_id = c.parent_id
UNION ALL
SELECT c.id, c.id, 0
FROM category c
WHERE c.name = 'Флагманские модели';

-- Добавляем клиента
INSERT INTO customer (name, address) VALUES ('Рамиль', 'г. Москва, ул. Производственная, д. 3');

-- Добавляем заказ
INSERT INTO "order" (customer_id) VALUES (1);

-- Добавляем товары
INSERT INTO product (name, quantity, price, category_id)
SELECT 'Телевизор', 10, 10000.00, id
FROM category
WHERE name = 'Электроника';

INSERT INTO product (name, quantity, price, category_id)
SELECT 'Смартфон', 20, 15000.00, id
FROM category
WHERE name = 'Смартфоны';