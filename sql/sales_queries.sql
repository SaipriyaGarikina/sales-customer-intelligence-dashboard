-- ============================================================
-- SALES & CUSTOMER INTELLIGENCE DASHBOARD
-- All SQL Queries with Interview Explanations
-- Database: SQLite (also works in MySQL / PostgreSQL)
-- ============================================================

-- ============================================================
-- SETUP: CREATE TABLE AND LOAD DATA
-- ============================================================
CREATE DATABASE sales_db;
USE sales_db;
CREATE TABLE IF NOT EXISTS sales (
    order_id        TEXT,
    customer_id     TEXT,
    customer_name   TEXT,
    customer_segment TEXT,
    region          TEXT,
    city            TEXT,
    order_date      DATE,
    ship_date       DATE,
    product_id      TEXT,
    product_name    TEXT,
    category        TEXT,
    sub_category    TEXT,
    quantity        INTEGER,
    unit_price      REAL,
    discount        REAL,
    profit          REAL,
    total_sales     REAL,
    profit_margin_pct REAL,
    order_year      INTEGER,
    order_month     INTEGER,
    order_month_name TEXT,
    order_quarter   INTEGER,
    ship_days       INTEGER
);


-- ============================================================
-- QUERY 1: MONTHLY SALES TREND
-- ============================================================
-- WHAT IT DOES:
--   Shows total sales and profit for each month.
--   Helps us see which months are doing well or poorly.
--   This is one of the FIRST things every business wants to know.
--
-- INTERVIEW ANSWER:
--   "I used this query to show monthly revenue trends.
--    I grouped data by year and month, and ordered it
--    chronologically so we can see the growth pattern clearly."
-- ============================================================

SELECT
    order_year,
    order_month,
    order_month_name,
    COUNT(DISTINCT order_id)         AS total_orders,
    SUM(quantity)                    AS total_units_sold,
    ROUND(SUM(total_sales), 2)       AS total_revenue,
    ROUND(SUM(profit), 2)            AS total_profit,
    ROUND(AVG(profit_margin_pct), 2) AS avg_profit_margin
FROM sales
GROUP BY order_year, order_month, order_month_name
ORDER BY order_year, order_month;


-- ============================================================
-- QUERY 2: YEARLY SALES COMPARISON
-- ============================================================
-- WHAT IT DOES:
--   Compares performance year over year (YoY).
--   A recruiter will always ask — "how did business grow?"
--   This query answers that directly.
-- ============================================================

SELECT
    order_year,
    COUNT(DISTINCT order_id)             AS total_orders,
    COUNT(DISTINCT customer_id)          AS unique_customers,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(AVG(profit_margin_pct), 2)     AS avg_profit_margin_pct,
    ROUND(SUM(total_sales) / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM sales
GROUP BY order_year
ORDER BY order_year;


-- ============================================================
-- QUERY 3: QUARTERLY PERFORMANCE
-- ============================================================
-- WHAT IT DOES:
--   Groups sales by quarter (Q1, Q2, Q3, Q4).
--   Businesses use quarters to track seasonal performance.
-- ============================================================

SELECT
    order_year,
    'Q' || order_quarter               AS quarter,
    ROUND(SUM(total_sales), 2)         AS revenue,
    ROUND(SUM(profit), 2)              AS profit,
    COUNT(DISTINCT order_id)           AS orders
FROM sales
GROUP BY order_year, order_quarter
ORDER BY order_year, order_quarter;


-- ============================================================
-- QUERY 4: TOP 10 PRODUCTS BY REVENUE
-- ============================================================
-- WHAT IT DOES:
--   Finds best-selling products by total revenue.
--   This tells the business — "which products bring the most money?"
--
-- INTERVIEW ANSWER:
--   "I identified top revenue products using GROUP BY on product_name
--    and sorted in descending order. I also included profit margin
--    to show that high revenue doesn't always mean high profit."
-- ============================================================

SELECT
    product_id,
    product_name,
    category,
    sub_category,
    COUNT(DISTINCT order_id)             AS times_ordered,
    SUM(quantity)                        AS units_sold,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(AVG(profit_margin_pct), 2)     AS avg_margin_pct
FROM sales
GROUP BY product_id, product_name, category, sub_category
ORDER BY total_revenue DESC
LIMIT 10;


-- ============================================================
-- QUERY 5: TOP CATEGORIES AND SUB-CATEGORIES
-- ============================================================
-- WHAT IT DOES:
--   Shows which product categories generate the most revenue.
--   Category-level analysis helps in inventory and marketing decisions.
-- ============================================================

SELECT
    category,
    sub_category,
    SUM(quantity)                        AS units_sold,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS profit_margin_pct
FROM sales
GROUP BY category, sub_category
ORDER BY total_revenue DESC;


-- ============================================================
-- QUERY 6: TOP 10 CUSTOMERS BY REVENUE
-- ============================================================
-- WHAT IT DOES:
--   Finds most valuable customers.
--   These are the people the business should keep happy!
--
-- INTERVIEW ANSWER:
--   "I used GROUP BY on customer_id to aggregate total sales
--    per customer, and identified our top 10 VIP customers
--    who contribute the most revenue."
-- ============================================================

SELECT
    customer_id,
    customer_name,
    customer_segment,
    region,
    city,
    COUNT(DISTINCT order_id)             AS total_orders,
    SUM(quantity)                        AS total_units,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(AVG(total_sales), 2)           AS avg_order_value
FROM sales
GROUP BY customer_id, customer_name, customer_segment, region, city
ORDER BY total_revenue DESC
LIMIT 10;


-- ============================================================
-- QUERY 7: REPEAT CUSTOMERS ANALYSIS
-- ============================================================
-- WHAT IT DOES:
--   Finds customers who ordered more than once.
--   Repeat customers = loyal customers = more profit for business.
--
-- INTERVIEW ANSWER:
--   "I used HAVING COUNT > 1 to filter customers with multiple orders.
--    Repeat customer rate is a key metric for customer retention."
-- ============================================================

SELECT
    customer_id,
    customer_name,
    customer_segment,
    COUNT(DISTINCT order_id)         AS total_orders,
    ROUND(SUM(total_sales), 2)       AS total_spent,
    MIN(order_date)                  AS first_order,
    MAX(order_date)                  AS last_order
FROM sales
GROUP BY customer_id, customer_name, customer_segment
HAVING COUNT(DISTINCT order_id) > 1
ORDER BY total_orders DESC;


-- ============================================================
-- QUERY 8: CUSTOMER SEGMENT PERFORMANCE
-- ============================================================
-- WHAT IT DOES:
--   Compares 3 customer types: Corporate, Consumer, Home Office.
--   Business teams use this to decide where to focus marketing.
-- ============================================================

SELECT
    customer_segment,
    COUNT(DISTINCT customer_id)          AS total_customers,
    COUNT(DISTINCT order_id)             AS total_orders,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(AVG(total_sales), 2)           AS avg_order_value,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS profit_margin_pct
FROM sales
GROUP BY customer_segment
ORDER BY total_revenue DESC;


-- ============================================================
-- QUERY 9: REGIONAL PERFORMANCE
-- ============================================================
-- WHAT IT DOES:
--   Which region (North, South, East, West) earns the most?
--   Helps in deciding where to expand or cut costs.
-- ============================================================

SELECT
    region,
    COUNT(DISTINCT city)                 AS cities_covered,
    COUNT(DISTINCT customer_id)          AS unique_customers,
    COUNT(DISTINCT order_id)             AS total_orders,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(AVG(profit_margin_pct), 2)     AS avg_margin_pct
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;


-- ============================================================
-- QUERY 10: PROFIT ANALYSIS — LOSS MAKING PRODUCTS
-- ============================================================
-- WHAT IT DOES:
--   Finds products where total profit is NEGATIVE (we are losing money).
--   This is a critical business insight — stop or fix these products.
--
-- INTERVIEW ANSWER:
--   "I used HAVING SUM(profit) < 0 to find loss-making products.
--    These are mostly due to high discounts or low pricing.
--    I recommended reducing discounts on these items."
-- ============================================================

SELECT
    product_id,
    product_name,
    category,
    sub_category,
    COUNT(DISTINCT order_id)             AS times_sold,
    SUM(quantity)                        AS units_sold,
    ROUND(SUM(total_sales), 2)           AS total_revenue,
    ROUND(SUM(profit), 2)                AS total_profit,
    ROUND(AVG(discount) * 100, 1)        AS avg_discount_pct
FROM sales
GROUP BY product_id, product_name, category, sub_category
HAVING SUM(profit) < 0
ORDER BY total_profit ASC;


-- ============================================================
-- QUERY 11: DISCOUNT vs PROFIT ANALYSIS
-- ============================================================
-- WHAT IT DOES:
--   Shows how discount percentage affects profit.
--   Too high a discount = loss for business!
-- ============================================================

SELECT
    CASE
        WHEN discount = 0             THEN '0% - No Discount'
        WHEN discount <= 0.10         THEN '1-10% Discount'
        WHEN discount <= 0.20         THEN '11-20% Discount'
        ELSE                               '21%+ Discount'
    END                                    AS discount_bucket,
    COUNT(DISTINCT order_id)               AS orders,
    ROUND(SUM(total_sales), 2)             AS revenue,
    ROUND(SUM(profit), 2)                  AS profit,
    ROUND(AVG(profit_margin_pct), 2)       AS avg_margin_pct
FROM sales
GROUP BY discount_bucket
ORDER BY avg_margin_pct DESC;


-- ============================================================
-- QUERY 12: RFM ANALYSIS (ADVANCED)
-- ============================================================
-- WHAT IT DOES:
--   RFM stands for:
--     R = Recency   → How recently did customer buy?
--     F = Frequency → How often do they buy?
--     M = Monetary  → How much do they spend?
--
--   This is used to segment customers into groups like:
--   Champions, Loyal, At Risk, Lost, etc.
--
-- INTERVIEW ANSWER:
--   "RFM is a marketing segmentation technique. I calculated
--    recency as days since last purchase, frequency as total orders,
--    and monetary as total spend. Then I scored each customer 1-5
--    and grouped them into meaningful business segments."
-- ============================================================

-- Part A: Calculate raw RFM values
WITH rfm_base AS (
    SELECT
        customer_id,
        customer_name,
        customer_segment,
        MAX(order_date)                          AS last_order_date,
        DATEDIFF('2024-12-31', MAX(order_date)) AS recency_days,
        COUNT(DISTINCT order_id)                 AS frequency,
        ROUND(SUM(total_sales), 2)               AS monetary
    FROM sales
    GROUP BY customer_id, customer_name, customer_segment
),

-- Part B: Assign scores 1-5 for each dimension
rfm_scored AS (
    SELECT
        customer_id,
        customer_name,
        customer_segment,
        last_order_date,
        recency_days,
        frequency,
        monetary,
        -- Recency Score: Bought recently = score 5 (good), long ago = score 1
        CASE
            WHEN recency_days <= 30  THEN 5
            WHEN recency_days <= 90  THEN 4
            WHEN recency_days <= 180 THEN 3
            WHEN recency_days <= 365 THEN 2
            ELSE 1
        END AS r_score,
        -- Frequency Score: Ordered many times = score 5
        CASE
            WHEN frequency >= 8  THEN 5
            WHEN frequency >= 6  THEN 4
            WHEN frequency >= 4  THEN 3
            WHEN frequency >= 2  THEN 2
            ELSE 1
        END AS f_score,
        -- Monetary Score: Spent a lot = score 5
        CASE
            WHEN monetary >= 300000 THEN 5
            WHEN monetary >= 150000 THEN 4
            WHEN monetary >= 75000  THEN 3
            WHEN monetary >= 30000  THEN 2
            ELSE 1
        END AS m_score
    FROM rfm_base
)

-- Part C: Label each customer segment
SELECT
    customer_id,
    customer_name,
    customer_segment,
    ROUND(recency_days, 0)  AS days_since_last_purchase,
    frequency               AS total_orders,
    monetary                AS total_spent,
    r_score,
    f_score,
    m_score,
    (r_score + f_score + m_score) AS rfm_total_score,
    CASE
        WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN '🏆 Champion'
        WHEN r_score >= 4 AND f_score >= 3                  THEN '⭐ Loyal Customer'
        WHEN r_score >= 3 AND f_score >= 1 AND m_score >= 3 THEN '💰 Potential Loyalist'
        WHEN r_score >= 4 AND f_score = 1                   THEN '🆕 New Customer'
        WHEN r_score <= 2 AND f_score >= 3                  THEN '⚠️ At Risk'
        WHEN r_score = 1  AND f_score >= 4                  THEN '😴 Hibernating'
        WHEN r_score = 1  AND f_score = 1                   THEN '💀 Lost Customer'
        ELSE                                                      '🔄 Needs Attention'
    END AS customer_label
FROM rfm_scored
ORDER BY rfm_total_score DESC;


-- ============================================================
-- QUERY 13: SHIPPING PERFORMANCE
-- ============================================================
-- WHAT IT DOES:
--   Analyzes how many days it takes to ship each order.
--   Slow shipping = unhappy customers = lost business.
-- ============================================================

SELECT
    CASE
        WHEN ship_days = 0 THEN 'Same Day'
        WHEN ship_days <= 3 THEN '1-3 Days (Fast)'
        WHEN ship_days <= 7 THEN '4-7 Days (Normal)'
        ELSE '8+ Days (Slow)'
    END                              AS shipping_speed,
    COUNT(DISTINCT order_id)         AS total_orders,
    ROUND(AVG(total_sales), 2)       AS avg_order_value,
    ROUND(SUM(total_sales), 2)       AS total_revenue
FROM sales
GROUP BY shipping_speed
ORDER BY total_orders DESC;


-- ============================================================
-- QUERY 14: CITY-LEVEL PERFORMANCE (TOP 10)
-- ============================================================

SELECT
    city,
    region,
    COUNT(DISTINCT customer_id)         AS customers,
    COUNT(DISTINCT order_id)            AS orders,
    ROUND(SUM(total_sales), 2)          AS revenue,
    ROUND(SUM(profit), 2)               AS profit
FROM sales
GROUP BY city, region
ORDER BY revenue DESC
LIMIT 10;
SELECT COUNT(*) FROM sales;
