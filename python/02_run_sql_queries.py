# ============================================================
# STEP 2: RUN SQL QUERIES & GENERATE RESULTS
# Project: Sales and Customer Intelligence Dashboard
# ============================================================

import pandas as pd
import sqlite3
import os

print("=" * 60)
print("  RUNNING ALL SQL QUERIES")
print("=" * 60)

# ── File paths ───────────────────────────────────────────────
base_dir     = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cleaned_csv  = os.path.join(base_dir, "data", "sales_data_cleaned.csv")
db_path      = os.path.join(base_dir, "data", "sales_database.db")
results_dir  = os.path.join(base_dir, "data", "query_results")
os.makedirs(results_dir, exist_ok=True)

# ── Load CSV and create SQLite database ──────────────────────
print("\n[1] Loading cleaned data into SQLite database...")
df = pd.read_csv(cleaned_csv)

conn = sqlite3.connect(db_path)
df.to_sql("sales", conn, if_exists="replace", index=False)
print(f"    ✅ {len(df)} rows loaded into 'sales' table")

# ── Helper function ──────────────────────────────────────────
def run_query(name, sql):
    print(f"\n{'─'*55}")
    print(f"  QUERY: {name}")
    print(f"{'─'*55}")
    result = pd.read_sql_query(sql, conn)
    print(result.to_string(index=False))
    # Save to CSV
    file = os.path.join(results_dir, f"{name.lower().replace(' ', '_')}.csv")
    result.to_csv(file, index=False)
    return result

# ── Q1: Monthly Sales Trend ──────────────────────────────────
run_query("Monthly Sales Trend", """
    SELECT order_year, order_month, order_month_name,
           COUNT(DISTINCT order_id)          AS total_orders,
           ROUND(SUM(total_sales), 2)        AS total_revenue,
           ROUND(SUM(profit), 2)             AS total_profit,
           ROUND(AVG(profit_margin_pct), 2)  AS avg_profit_margin
    FROM sales
    GROUP BY order_year, order_month, order_month_name
    ORDER BY order_year, order_month
""")

# ── Q2: Yearly Comparison ────────────────────────────────────
run_query("Yearly Sales Comparison", """
    SELECT order_year,
           COUNT(DISTINCT order_id)          AS total_orders,
           COUNT(DISTINCT customer_id)       AS unique_customers,
           ROUND(SUM(total_sales), 2)        AS total_revenue,
           ROUND(SUM(profit), 2)             AS total_profit,
           ROUND(SUM(total_sales)/COUNT(DISTINCT order_id), 2) AS avg_order_value
    FROM sales
    GROUP BY order_year
    ORDER BY order_year
""")

# ── Q3: Top 10 Products ──────────────────────────────────────
run_query("Top 10 Products", """
    SELECT product_name, category,
           SUM(quantity)                     AS units_sold,
           ROUND(SUM(total_sales), 2)        AS total_revenue,
           ROUND(SUM(profit), 2)             AS total_profit,
           ROUND(AVG(profit_margin_pct), 2)  AS avg_margin_pct
    FROM sales
    GROUP BY product_name, category
    ORDER BY total_revenue DESC
    LIMIT 10
""")

# ── Q4: Category Performance ─────────────────────────────────
run_query("Category Performance", """
    SELECT category,
           COUNT(DISTINCT order_id)          AS orders,
           ROUND(SUM(total_sales), 2)        AS revenue,
           ROUND(SUM(profit), 2)             AS profit,
           ROUND(SUM(profit)*100.0/NULLIF(SUM(total_sales),0), 2) AS margin_pct
    FROM sales
    GROUP BY category
    ORDER BY revenue DESC
""")

# ── Q5: Top Customers ────────────────────────────────────────
run_query("Top 10 Customers", """
    SELECT customer_name, customer_segment, region,
           COUNT(DISTINCT order_id)          AS total_orders,
           ROUND(SUM(total_sales), 2)        AS total_revenue,
           ROUND(SUM(profit), 2)             AS total_profit
    FROM sales
    GROUP BY customer_name, customer_segment, region
    ORDER BY total_revenue DESC
    LIMIT 10
""")

# ── Q6: Repeat Customers ─────────────────────────────────────
run_query("Repeat Customers", """
    SELECT customer_name, customer_segment,
           COUNT(DISTINCT order_id)          AS total_orders,
           ROUND(SUM(total_sales), 2)        AS total_spent
    FROM sales
    GROUP BY customer_name, customer_segment
    HAVING COUNT(DISTINCT order_id) > 1
    ORDER BY total_orders DESC
""")

# ── Q7: Loss Making Products ─────────────────────────────────
run_query("Loss Making Products", """
    SELECT product_name, category, sub_category,
           COUNT(DISTINCT order_id)          AS times_sold,
           ROUND(SUM(total_sales), 2)        AS revenue,
           ROUND(SUM(profit), 2)             AS total_profit,
           ROUND(AVG(discount)*100, 1)       AS avg_discount_pct
    FROM sales
    GROUP BY product_name, category, sub_category
    HAVING SUM(profit) < 0
    ORDER BY total_profit ASC
""")

# ── Q8: Regional Performance ─────────────────────────────────
run_query("Regional Performance", """
    SELECT region,
           COUNT(DISTINCT customer_id)       AS customers,
           COUNT(DISTINCT order_id)          AS orders,
           ROUND(SUM(total_sales), 2)        AS revenue,
           ROUND(SUM(profit), 2)             AS profit,
           ROUND(AVG(profit_margin_pct), 2)  AS avg_margin_pct
    FROM sales
    GROUP BY region
    ORDER BY revenue DESC
""")

# ── Q9: Customer Segment ─────────────────────────────────────
run_query("Customer Segment Analysis", """
    SELECT customer_segment,
           COUNT(DISTINCT customer_id)       AS customers,
           COUNT(DISTINCT order_id)          AS orders,
           ROUND(SUM(total_sales), 2)        AS revenue,
           ROUND(SUM(profit), 2)             AS profit,
           ROUND(AVG(total_sales), 2)        AS avg_order_value
    FROM sales
    GROUP BY customer_segment
    ORDER BY revenue DESC
""")

# ── Q10: RFM Analysis ────────────────────────────────────────
run_query("RFM Customer Segmentation", """
    WITH rfm_base AS (
        SELECT customer_id, customer_name, customer_segment,
               MAX(order_date)                             AS last_order_date,
               JULIANDAY('2024-12-31') - JULIANDAY(MAX(order_date)) AS recency_days,
               COUNT(DISTINCT order_id)                    AS frequency,
               ROUND(SUM(total_sales), 2)                  AS monetary
        FROM sales
        GROUP BY customer_id, customer_name, customer_segment
    ),
    rfm_scored AS (
        SELECT *,
               CASE WHEN recency_days <= 30  THEN 5
                    WHEN recency_days <= 90  THEN 4
                    WHEN recency_days <= 180 THEN 3
                    WHEN recency_days <= 365 THEN 2
                    ELSE 1 END AS r_score,
               CASE WHEN frequency >= 8 THEN 5
                    WHEN frequency >= 6 THEN 4
                    WHEN frequency >= 4 THEN 3
                    WHEN frequency >= 2 THEN 2
                    ELSE 1 END AS f_score,
               CASE WHEN monetary >= 300000 THEN 5
                    WHEN monetary >= 150000 THEN 4
                    WHEN monetary >= 75000  THEN 3
                    WHEN monetary >= 30000  THEN 2
                    ELSE 1 END AS m_score
        FROM rfm_base
    )
    SELECT customer_name, customer_segment,
           ROUND(recency_days, 0) AS recency_days,
           frequency, monetary,
           r_score, f_score, m_score,
           (r_score + f_score + m_score) AS rfm_total,
           CASE
               WHEN r_score >= 4 AND f_score >= 4 AND m_score >= 4 THEN 'Champion'
               WHEN r_score >= 4 AND f_score >= 3                  THEN 'Loyal Customer'
               WHEN r_score >= 3 AND m_score >= 3                  THEN 'Potential Loyalist'
               WHEN r_score >= 4 AND f_score = 1                   THEN 'New Customer'
               WHEN r_score <= 2 AND f_score >= 3                  THEN 'At Risk'
               WHEN r_score = 1  AND f_score = 1                   THEN 'Lost Customer'
               ELSE 'Needs Attention'
           END AS customer_segment_rfm
    FROM rfm_scored
    ORDER BY rfm_total DESC
""")

conn.close()

print("\n" + "=" * 60)
print("  ALL QUERIES EXECUTED SUCCESSFULLY!")
print(f"  Results saved in: data/query_results/")
print("=" * 60)
