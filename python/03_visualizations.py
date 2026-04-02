# ============================================================
# STEP 3: DATA VISUALIZATION (EDA)
# Project: Sales and Customer Intelligence Dashboard
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import sqlite3
import os

# ── Setup ────────────────────────────────────────────────────
base_dir    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_path     = os.path.join(base_dir, "data", "sales_database.db")
charts_dir  = os.path.join(base_dir, "data", "charts")
os.makedirs(charts_dir, exist_ok=True)

conn = sqlite3.connect(db_path)

# ── Color palette ─────────────────────────────────────────────
COLORS = ['#2563EB', '#16A34A', '#DC2626', '#D97706', '#7C3AED',
          '#0891B2', '#BE185D', '#059669', '#EA580C', '#4F46E5']

plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.dpi': 120
})

print("=" * 55)
print("  GENERATING CHARTS FOR PORTFOLIO")
print("=" * 55)

# ── CHART 1: Monthly Revenue & Profit ────────────────────────
df_monthly = pd.read_sql("""
    SELECT order_year || '-' || printf('%02d', order_month) AS month_label,
           ROUND(SUM(total_sales), 0) AS revenue,
           ROUND(SUM(profit), 0)      AS profit
    FROM sales
    GROUP BY order_year, order_month
    ORDER BY order_year, order_month
""", conn)

fig, ax = plt.subplots(figsize=(14, 5))
ax.plot(df_monthly['month_label'], df_monthly['revenue'], marker='o',
        color=COLORS[0], linewidth=2, label='Revenue', markersize=5)
ax.plot(df_monthly['month_label'], df_monthly['profit'], marker='s',
        color=COLORS[1], linewidth=2, label='Profit', markersize=5)
ax.set_title('Monthly Revenue & Profit Trend (2023–2024)', fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Month', fontsize=10)
ax.set_ylabel('Amount (₹)', fontsize=10)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x:,.0f}'))
ax.tick_params(axis='x', rotation=45, labelsize=7)
ax.legend()
ax.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart1_monthly_trend.png'))
plt.close()
print("✅ Chart 1 saved: Monthly Revenue & Profit Trend")

# ── CHART 2: Revenue by Category ─────────────────────────────
df_cat = pd.read_sql("""
    SELECT category, ROUND(SUM(total_sales), 0) AS revenue,
           ROUND(SUM(profit), 0) AS profit
    FROM sales GROUP BY category ORDER BY revenue DESC
""", conn)

fig, axes = plt.subplots(1, 2, figsize=(12, 5))
axes[0].bar(df_cat['category'], df_cat['revenue'], color=COLORS[:3])
axes[0].set_title('Revenue by Category', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Revenue (₹)')
axes[0].yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))

axes[1].pie(df_cat['profit'], labels=df_cat['category'], autopct='%1.1f%%',
            colors=COLORS[:3], startangle=90)
axes[1].set_title('Profit Share by Category', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart2_category_analysis.png'))
plt.close()
print("✅ Chart 2 saved: Category Revenue & Profit")

# ── CHART 3: Top 10 Products ──────────────────────────────────
df_prod = pd.read_sql("""
    SELECT product_name, ROUND(SUM(total_sales), 0) AS revenue
    FROM sales GROUP BY product_name ORDER BY revenue DESC LIMIT 10
""", conn)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(df_prod['product_name'][::-1], df_prod['revenue'][::-1], color=COLORS[0])
ax.set_title('Top 10 Products by Revenue', fontsize=13, fontweight='bold')
ax.set_xlabel('Revenue (₹)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
for bar in bars:
    ax.text(bar.get_width() + 5000, bar.get_y() + bar.get_height()/2,
            f'₹{bar.get_width()/1e6:.2f}M', va='center', fontsize=8)
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart3_top_products.png'))
plt.close()
print("✅ Chart 3 saved: Top 10 Products")

# ── CHART 4: Top 10 Customers ────────────────────────────────
df_cust = pd.read_sql("""
    SELECT customer_name, ROUND(SUM(total_sales), 0) AS revenue
    FROM sales GROUP BY customer_name ORDER BY revenue DESC LIMIT 10
""", conn)

fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df_cust['customer_name'][::-1], df_cust['revenue'][::-1],
        color=[COLORS[i % len(COLORS)] for i in range(len(df_cust))])
ax.set_title('Top 10 Customers by Revenue', fontsize=13, fontweight='bold')
ax.set_xlabel('Revenue (₹)')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.2f}M'))
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart4_top_customers.png'))
plt.close()
print("✅ Chart 4 saved: Top 10 Customers")

# ── CHART 5: Regional Sales ──────────────────────────────────
df_region = pd.read_sql("""
    SELECT region, ROUND(SUM(total_sales), 0) AS revenue,
           ROUND(SUM(profit), 0) AS profit
    FROM sales GROUP BY region ORDER BY revenue DESC
""", conn)

fig, ax = plt.subplots(figsize=(9, 5))
x = range(len(df_region))
width = 0.35
ax.bar([i - width/2 for i in x], df_region['revenue'], width, label='Revenue', color=COLORS[0])
ax.bar([i + width/2 for i in x], df_region['profit'], width, label='Profit', color=COLORS[1])
ax.set_xticks(x)
ax.set_xticklabels(df_region['region'])
ax.set_title('Revenue & Profit by Region', fontsize=13, fontweight='bold')
ax.set_ylabel('Amount (₹)')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'₹{x/1e6:.1f}M'))
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart5_regional_analysis.png'))
plt.close()
print("✅ Chart 5 saved: Regional Analysis")

# ── CHART 6: RFM Segment Distribution ────────────────────────
df_rfm = pd.read_sql("""
    WITH rfm_base AS (
        SELECT customer_id, MAX(order_date) AS last_date,
               JULIANDAY('2024-12-31') - JULIANDAY(MAX(order_date)) AS recency_days,
               COUNT(DISTINCT order_id) AS frequency,
               SUM(total_sales) AS monetary
        FROM sales GROUP BY customer_id
    ),
    rfm_scored AS (
        SELECT *,
            CASE WHEN recency_days <= 30  THEN 5 WHEN recency_days <= 90  THEN 4
                 WHEN recency_days <= 180 THEN 3 WHEN recency_days <= 365 THEN 2 ELSE 1 END AS r,
            CASE WHEN frequency >= 8 THEN 5 WHEN frequency >= 6 THEN 4
                 WHEN frequency >= 4 THEN 3 WHEN frequency >= 2 THEN 2 ELSE 1 END AS f,
            CASE WHEN monetary >= 300000 THEN 5 WHEN monetary >= 150000 THEN 4
                 WHEN monetary >= 75000  THEN 3 WHEN monetary >= 30000  THEN 2 ELSE 1 END AS m
        FROM rfm_base
    )
    SELECT
        CASE WHEN r>=4 AND f>=4 AND m>=4 THEN 'Champion'
             WHEN r>=4 AND f>=3          THEN 'Loyal'
             WHEN r>=3 AND m>=3          THEN 'Potential Loyalist'
             WHEN r>=4 AND f=1           THEN 'New Customer'
             WHEN r<=2 AND f>=3          THEN 'At Risk'
             ELSE 'Needs Attention' END AS segment,
        COUNT(*) AS customers
    FROM rfm_scored
    GROUP BY segment ORDER BY customers DESC
""", conn)

fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(df_rfm['segment'], df_rfm['customers'],
       color=[COLORS[i] for i in range(len(df_rfm))])
ax.set_title('RFM Customer Segments Distribution', fontsize=13, fontweight='bold')
ax.set_xlabel('Customer Segment')
ax.set_ylabel('Number of Customers')
for i, v in enumerate(df_rfm['customers']):
    ax.text(i, v + 0.1, str(v), ha='center', fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart6_rfm_segments.png'))
plt.close()
print("✅ Chart 6 saved: RFM Customer Segments")

# ── CHART 7: Discount vs Profit ──────────────────────────────
df_disc = pd.read_sql("""
    SELECT CASE WHEN discount=0 THEN '0% No Discount'
                WHEN discount<=0.10 THEN '1-10%'
                WHEN discount<=0.20 THEN '11-20%'
                ELSE '21%+' END AS bucket,
           ROUND(AVG(profit_margin_pct), 2) AS avg_margin,
           COUNT(*) AS orders
    FROM sales
    GROUP BY bucket
""", conn)

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(df_disc['bucket'], df_disc['avg_margin'],
              color=[COLORS[1] if v > 0 else COLORS[2] for v in df_disc['avg_margin']])
ax.axhline(0, color='black', linewidth=0.8, linestyle='--')
ax.set_title('Average Profit Margin by Discount Level', fontsize=13, fontweight='bold')
ax.set_xlabel('Discount Level')
ax.set_ylabel('Avg Profit Margin (%)')
for bar in bars:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
            f'{bar.get_height():.1f}%', ha='center', fontweight='bold', fontsize=9)
plt.tight_layout()
plt.savefig(os.path.join(charts_dir, 'chart7_discount_profit.png'))
plt.close()
print("✅ Chart 7 saved: Discount vs Profit Margin")

conn.close()

print("\n" + "=" * 55)
print("  ALL CHARTS SAVED → data/charts/")
print("=" * 55)
