
-- =====================================================
-- 01_foundations.sql
-- Basic SQL operations on Blinkit delivery data
-- =====================================================

-- (a) WHERE: Stores located in Mumbai

SELECT *
FROM dark_stores
WHERE city = 'Mumbai';


-- (b) DISTINCT: List of unique clusters

SELECT DISTINCT cluster
FROM dark_stores
ORDER BY cluster;


-- (c) LIKE: Store names beginning with Powai

SELECT *
FROM dark_stores
WHERE store_name LIKE 'Powai%'
ORDER BY store_id;


-- (d) ORDER BY + LIMIT: Five slowest delivered orders
-- Ties are resolved using order_id ascending

SELECT order_id,
       store_id,
       order_date,
       category,
       delivery_minutes
FROM orders
WHERE status = 'Delivered'
ORDER BY delivery_minutes DESC, order_id ASC
LIMIT 5;


-- (e) BETWEEN: Orders delivered in 11 to 15 minutes

SELECT *
FROM orders
WHERE status = 'Delivered'
  AND delivery_minutes BETWEEN 11 AND 15
ORDER BY order_id;


-- (f) IS NULL: Orders without delivery time

SELECT *
FROM orders
WHERE delivery_minutes IS NULL
ORDER BY order_id;


-- (g) Alias: Temporary calculated column

SELECT order_id,
       delivery_minutes,
       delivery_minutes - 10 AS minutes_over_sla
FROM orders
WHERE status = 'Delivered'
ORDER BY order_id;
