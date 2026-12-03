
-- Check SQLite version
SELECT sqlite_version() AS sqlite_version;

-- Count dark stores
SELECT COUNT(*) AS total_stores
FROM dark_stores;

-- Count operating hours
SELECT COUNT(*) AS total_hour_bands
FROM hour_bands;

-- Count total orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- Verify order status distribution
SELECT status, COUNT(*) AS order_count
FROM orders
GROUP BY status
ORDER BY status;

-- Verify date range
SELECT MIN(order_date) AS first_date,
       MAX(order_date) AS last_date
FROM orders;

-- Verify SLA and cancellation consistency
SELECT COUNT(*) AS invalid_orders
FROM orders
WHERE
    (status = 'Cancelled'
     AND (delivery_minutes IS NOT NULL OR within_sla IS NOT NULL))
    OR
    (status = 'Delivered'
     AND (
         delivery_minutes IS NULL
         OR within_sla IS NULL
         OR within_sla != CASE
             WHEN delivery_minutes <= 10 THEN 1
             ELSE 0
         END
     ));

-- Check foreign key consistency
PRAGMA foreign_key_check;
-- Verify SLA compliance counts
SELECT
    COUNT(*) AS delivered_orders,
    SUM(CASE WHEN delivery_minutes <= 10 THEN 1 ELSE 0 END) AS on_time,
    SUM(CASE WHEN delivery_minutes > 10 THEN 1 ELSE 0 END) AS late_orders
FROM orders
WHERE status = 'Delivered';