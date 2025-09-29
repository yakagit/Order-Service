--2.1
SELECT 
    c.name AS customer_name,
    SUM(oi.quantity * oi.unit_price) AS total_sum
FROM customer c
JOIN "order" o ON o.customer_id = c.id
JOIN order_item oi ON oi.order_id = o.id
GROUP BY c.id, c.name
ORDER BY total_sum DESC;

--2.2
SELECT 
    p.id AS category_id,
    p.name AS category_name,
    COUNT(c.id) AS children_count
FROM category p
LEFT JOIN category c ON c.parent_id = p.id
GROUP BY p.id, p.name
ORDER BY p.id;


--2.3.1
CREATE OR REPLACE VIEW top5_products_last_month AS
SELECT 
    p.name AS product_name,
    root_cat.name AS root_category,
    SUM(oi.quantity) AS total_sold
FROM order_item oi
JOIN "order" o ON o.id = oi.order_id
JOIN product p ON p.id = oi.product_id
JOIN category_closure cc 
    ON cc.descendant_id = p.category_id AND cc.depth = (
        SELECT MIN(depth) FROM category_closure 
        WHERE descendant_id = p.category_id
    ) -- берём только ближайшего предка = корневую категорию
JOIN category root_cat ON root_cat.id = cc.ancestor_id
WHERE o.order_date >= (CURRENT_DATE - INTERVAL '1 month')
GROUP BY p.name, root_cat.name
ORDER BY total_sold DESC
LIMIT 5;

--2.3.2
CREATE MATERIALIZED VIEW mv_top_products_monthly AS
SELECT 
    p.id AS product_id,
    SUM(oi.quantity) AS total_sold
FROM order_item oi
JOIN "order" o ON o.id = oi.order_id
JOIN product p ON p.id = oi.product_id
WHERE o.order_date >= (CURRENT_DATE - INTERVAL '1 month')
GROUP BY p.id;