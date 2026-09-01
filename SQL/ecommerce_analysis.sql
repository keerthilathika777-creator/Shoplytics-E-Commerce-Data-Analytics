-- ============================================================
-- E-COMMERCE SALES AND CUSTOMER ANALYTICS
-- SQL ANALYSIS
-- ============================================================

-- ============================================================
-- 1. BASIC DATASET INFORMATION
-- ============================================================

-- Total number of orders
SELECT COUNT(DISTINCT order_id) AS total_orders
FROM master_orders;


-- Total customers
SELECT COUNT(DISTINCT customer_id) AS total_customers
FROM master_orders;


-- Total revenue
SELECT
    SUM(total_payment_value) AS total_revenue
FROM master_orders;


-- Average order value
SELECT
    AVG(total_payment_value) AS average_order_value
FROM master_orders;


-- ============================================================
-- 2. ORDER STATUS ANALYSIS
-- ============================================================

SELECT
    order_status,
    COUNT(*) AS order_count
FROM master_orders
GROUP BY order_status
ORDER BY order_count DESC;


-- ============================================================
-- 3. MONTHLY SALES ANALYSIS
-- ============================================================

SELECT
    purchase_year,
    purchase_month,
    SUM(total_payment_value) AS monthly_revenue,
    COUNT(DISTINCT order_id) AS monthly_orders
FROM master_orders
GROUP BY
    purchase_year,
    purchase_month
ORDER BY
    purchase_year,
    purchase_month;


-- ============================================================
-- 4. YEARLY SALES ANALYSIS
-- ============================================================

SELECT
    purchase_year,
    SUM(total_payment_value) AS yearly_revenue,
    COUNT(DISTINCT order_id) AS total_orders
FROM master_orders
GROUP BY purchase_year
ORDER BY purchase_year;


-- ============================================================
-- 5. PAYMENT METHOD ANALYSIS
-- ============================================================

SELECT
    primary_payment_type,
    COUNT(*) AS order_count,
    SUM(total_payment_value) AS total_payment
FROM master_orders
GROUP BY primary_payment_type
ORDER BY order_count DESC;


-- ============================================================
-- 6. INSTALLMENT ANALYSIS
-- ============================================================

SELECT
    max_installments,
    COUNT(*) AS order_count
FROM master_orders
GROUP BY max_installments
ORDER BY max_installments;


-- ============================================================
-- 7. CUSTOMER ANALYSIS
-- ============================================================

SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS order_count,
    SUM(total_payment_value) AS total_spent
FROM master_orders
GROUP BY customer_id
ORDER BY total_spent DESC;


-- ============================================================
-- 8. TOP CUSTOMERS
-- ============================================================

SELECT
    customer_id,
    COUNT(DISTINCT order_id) AS order_count,
    SUM(total_payment_value) AS total_spent
FROM master_orders
GROUP BY customer_id
ORDER BY total_spent DESC
LIMIT 10;


-- ============================================================
-- 9. REVIEW SCORE ANALYSIS
-- ============================================================

SELECT
    average_review_score,
    COUNT(*) AS order_count
FROM master_orders
WHERE average_review_score IS NOT NULL
GROUP BY average_review_score
ORDER BY average_review_score DESC;


-- ============================================================
-- 10. CUSTOMER SATISFACTION ANALYSIS
-- ============================================================

SELECT
    order_satisfaction_category,
    COUNT(*) AS order_count
FROM master_orders
WHERE order_satisfaction_category IS NOT NULL
GROUP BY order_satisfaction_category
ORDER BY order_count DESC;


-- ============================================================
-- 11. DELIVERY STATUS ANALYSIS
-- ============================================================

SELECT
    delivery_status,
    COUNT(*) AS order_count
FROM master_orders
GROUP BY delivery_status
ORDER BY order_count DESC;


-- ============================================================
-- 12. DELIVERY PERFORMANCE
-- ============================================================

SELECT
    AVG(delivery_days) AS average_delivery_days,
    MIN(delivery_days) AS minimum_delivery_days,
    MAX(delivery_days) AS maximum_delivery_days
FROM master_orders
WHERE delivery_days IS NOT NULL;


-- ============================================================
-- 13. LATE DELIVERY ANALYSIS
-- ============================================================

SELECT
    COUNT(*) AS late_orders
FROM master_orders
WHERE delivery_delay_days > 0;


-- ============================================================
-- 14. DELIVERY DELAY BY STATUS
-- ============================================================

SELECT
    delivery_status,
    COUNT(*) AS order_count,
    AVG(delivery_delay_days) AS average_delay
FROM master_orders
WHERE delivery_delay_days IS NOT NULL
GROUP BY delivery_status
ORDER BY average_delay DESC;


-- ============================================================
-- 15. ORDERS WITH MISSING REVIEWS
-- ============================================================

SELECT
    COUNT(*) AS orders_without_reviews
FROM master_orders
WHERE average_review_score IS NULL;


-- ============================================================
-- 16. ORDERS WITH REVIEW COMMENTS
-- ============================================================

SELECT
    has_review_comment,
    COUNT(*) AS order_count
FROM master_orders
GROUP BY has_review_comment
ORDER BY has_review_comment DESC;


-- ============================================================
-- 17. ORDERS WITH MULTIPLE PAYMENTS
-- ============================================================

SELECT
    COUNT(*) AS multiple_payment_orders
FROM master_orders
WHERE payment_count > 1;


-- ============================================================
-- 18. HIGH VALUE ORDERS
-- ============================================================

SELECT
    order_id,
    customer_id,
    total_payment_value
FROM master_orders
ORDER BY total_payment_value DESC
LIMIT 10;


-- ============================================================
-- 19. HIGH FREIGHT VALUE ORDERS
-- ============================================================

SELECT
    order_id,
    total_freight_value
FROM master_orders
ORDER BY total_freight_value DESC
LIMIT 10;


-- ============================================================
-- 20. FINAL DATA QUALITY CHECK
-- ============================================================

-- Check duplicate order IDs
SELECT
    order_id,
    COUNT(*) AS duplicate_count
FROM master_orders
GROUP BY order_id
HAVING COUNT(*) > 1;


-- Check missing payment values
SELECT
    COUNT(*) AS missing_payment_values
FROM master_orders
WHERE total_payment_value IS NULL;


-- Check missing review scores
SELECT
    COUNT(*) AS missing_review_scores
FROM master_orders
WHERE average_review_score IS NULL;


-- ============================================================
-- END OF SQL ANALYSIS
-- ============================================================