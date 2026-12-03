
-- =====================================================
-- 02_aggregation_joins.sql
-- Compliance aggregation and joins
-- =====================================================

-- (a1) Overall compliance using the official <= 10 rule

SELECT
    COUNT(delivery_minutes) AS delivered_orders,
    SUM(within_sla) AS within_sla_orders,
    ROUND(
        SUM(within_sla) * 100.0 /
        COUNT(delivery_minutes), 2
    ) AS overall_compliance_pct
FROM orders;


-- (a2) Alternative boundary: strictly below 10 minutes

SELECT ROUND(
    COUNT(*) * 100.0 /
    (SELECT COUNT(delivery_minutes) FROM orders),
    2
) AS strictly_under_10_pct
FROM orders
WHERE delivery_minutes < 10;


-- (b1) Compliance by city using INNER JOIN

SELECT
    d.city,
    COUNT(o.delivery_minutes) AS delivered_orders,
    SUM(o.within_sla) AS within_sla_orders,
    ROUND(
        SUM(o.within_sla) * 100.0 /
        COUNT(o.delivery_minutes), 2
    ) AS compliance_pct
FROM orders AS o
INNER JOIN dark_stores AS d
    ON o.store_id = d.store_id
WHERE o.status = 'Delivered'
GROUP BY d.city
ORDER BY compliance_pct ASC;


-- (b2) Compliance by cluster using INNER JOIN

SELECT
    d.city,
    d.cluster,
    COUNT(o.delivery_minutes) AS delivered_orders,
    SUM(o.within_sla) AS within_sla_orders,
    ROUND(
        SUM(o.within_sla) * 100.0 /
        COUNT(o.delivery_minutes), 2
    ) AS compliance_pct
FROM orders AS o
INNER JOIN dark_stores AS d
    ON o.store_id = d.store_id
WHERE o.status = 'Delivered'
GROUP BY d.city, d.cluster
ORDER BY compliance_pct ASC;


-- (c) Compliance by hour band

SELECT
    h.band,
    COUNT(o.delivery_minutes) AS delivered_orders,
    SUM(o.within_sla) AS within_sla_orders,
    ROUND(
        SUM(o.within_sla) * 100.0 /
        COUNT(o.delivery_minutes), 2
    ) AS compliance_pct
FROM orders AS o
INNER JOIN hour_bands AS h
    ON STRFTIME('%H', o.order_ts) = h.hour_text
WHERE o.status = 'Delivered'
GROUP BY h.band
ORDER BY compliance_pct ASC;


-- (d) Category compliance
-- Keep categories with more than 1000 delivered orders

SELECT
    category,
    COUNT(delivery_minutes) AS delivered_orders,
    ROUND(
        SUM(within_sla) * 100.0 /
        COUNT(delivery_minutes), 2
    ) AS compliance_pct
FROM orders
WHERE status = 'Delivered'
GROUP BY category
HAVING COUNT(delivery_minutes) > 1000
ORDER BY compliance_pct ASC;


-- (e) LEFT JOIN: Orders handled by every store
-- COUNT(o.order_id) correctly returns zero for inactive stores

SELECT
    d.store_id,
    d.store_name,
    d.city,
    d.cluster,
    COUNT(o.order_id) AS orders_handled
FROM dark_stores AS d
LEFT JOIN orders AS o
    ON d.store_id = o.store_id
GROUP BY d.store_id, d.store_name, d.city, d.cluster
ORDER BY orders_handled ASC, d.store_id ASC;
