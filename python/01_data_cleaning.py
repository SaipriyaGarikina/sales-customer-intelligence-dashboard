# ============================================================
# STEP 1: DATA CLEANING SCRIPT
# Project: Sales and Customer Intelligence Dashboard
# Author: Data Analyst Portfolio Project
# ============================================================

import pandas as pd
import numpy as np
import os

# ── Load the dataset ─────────────────────────────────────────
print("=" * 55)
print("  SALES DATA CLEANING PROCESS")
print("=" * 55)

# Get the path relative to this script
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data_path = os.path.join(base_dir, "data", "sales_data.csv")

df = pd.read_csv(data_path)

print(f"\n✅ Data Loaded Successfully!")
print(f"   Total Rows    : {df.shape[0]}")
print(f"   Total Columns : {df.shape[1]}")

# ── STEP 1: Check basic info ──────────────────────────────────
print("\n" + "─" * 55)
print("STEP 1: Dataset Overview")
print("─" * 55)
print(df.dtypes)

# ── STEP 2: Check for missing values ─────────────────────────
print("\n" + "─" * 55)
print("STEP 2: Missing Values Check")
print("─" * 55)
missing = df.isnull().sum()
print(missing[missing > 0] if missing.sum() > 0 else "✅ No missing values found!")

# Simulate some issues to show cleaning steps
print("\n[Simulating real-world data issues for demo...]")

# Add some dirty data
df_dirty = df.copy()
df_dirty.loc[2, 'customer_name'] = None           # Missing name
df_dirty.loc[5, 'unit_price'] = None               # Missing price
df_dirty.loc[8, 'order_date'] = '15-03/2023'      # Bad date format
df_dirty.loc[10, 'quantity'] = -3                  # Negative quantity (invalid)
df_dirty.loc[13, 'discount'] = 1.5                 # Discount > 1 (invalid: 150%)
df_dirty.loc[0, 'customer_name'] = '  aarav shah  ' # Extra spaces, lowercase

print("✅ Dirty data created for demonstration\n")

# ── STEP 3: Fix missing values ────────────────────────────────
print("─" * 55)
print("STEP 3: Fixing Missing Values")
print("─" * 55)

# Fill missing customer name with 'Unknown'
df_dirty['customer_name'] = df_dirty['customer_name'].fillna('Unknown Customer')
print("✅ Missing customer names → filled with 'Unknown Customer'")

# Fill missing price with median price of that product
df_dirty['unit_price'] = df_dirty.groupby('product_id')['unit_price'].transform(
    lambda x: x.fillna(x.median())
)
print("✅ Missing unit_price → filled with product median price")

# ── STEP 4: Fix date formats ──────────────────────────────────
print("\n" + "─" * 55)
print("STEP 4: Fixing Date Formats")
print("─" * 55)

df_dirty['order_date'] = pd.to_datetime(df_dirty['order_date'], errors='coerce')
df_dirty['ship_date']  = pd.to_datetime(df_dirty['ship_date'],  errors='coerce')

# Fill any NaT dates with forward fill
df_dirty['order_date'] = df_dirty['order_date'].ffill()
df_dirty['ship_date'] = df_dirty['ship_date'].ffill()

print("✅ Dates standardized to YYYY-MM-DD format")
print(f"   Sample: {df_dirty['order_date'].iloc[0]}")

# ── STEP 5: Extract date features ────────────────────────────
df_dirty['order_year']  = df_dirty['order_date'].dt.year
df_dirty['order_month'] = df_dirty['order_date'].dt.month
df_dirty['order_month_name'] = df_dirty['order_date'].dt.strftime('%B')
df_dirty['order_quarter'] = df_dirty['order_date'].dt.quarter
df_dirty['ship_days'] = (df_dirty['ship_date'] - df_dirty['order_date']).dt.days

print("✅ New columns added: year, month, quarter, ship_days")

# ── STEP 6: Fix invalid quantity ─────────────────────────────
print("\n" + "─" * 55)
print("STEP 5: Fixing Invalid Values")
print("─" * 55)

# Remove rows with negative quantity
before = len(df_dirty)
df_dirty = df_dirty[df_dirty['quantity'] > 0]
after = len(df_dirty)
print(f"✅ Removed {before - after} rows with negative quantity")

# Fix discount > 1 (cap at 0.5 max)
invalid_discount = df_dirty[df_dirty['discount'] > 1].shape[0]
df_dirty['discount'] = df_dirty['discount'].clip(0, 0.5)
print(f"✅ Fixed {invalid_discount} rows with discount > 100% → capped at 50%")

# ── STEP 7: Clean text columns ───────────────────────────────
print("\n" + "─" * 55)
print("STEP 6: Cleaning Text Columns")
print("─" * 55)

# Trim spaces and title-case names
df_dirty['customer_name'] = df_dirty['customer_name'].str.strip().str.title()
df_dirty['product_name']  = df_dirty['product_name'].str.strip().str.title()
df_dirty['category']      = df_dirty['category'].str.strip().str.title()
df_dirty['region']        = df_dirty['region'].str.strip().str.title()
df_dirty['city']          = df_dirty['city'].str.strip().str.title()

print("✅ Trimmed whitespace from all text columns")
print("✅ Standardized text to Title Case")

# ── STEP 8: Check for duplicates ─────────────────────────────
print("\n" + "─" * 55)
print("STEP 7: Removing Duplicate Rows")
print("─" * 55)

dupes = df_dirty.duplicated(subset=['order_id']).sum()
df_dirty.drop_duplicates(subset=['order_id'], keep='first', inplace=True)
print(f"✅ Removed {dupes} duplicate order IDs")

# ── STEP 9: Add calculated columns ───────────────────────────
print("\n" + "─" * 55)
print("STEP 8: Adding Calculated Business Columns")
print("─" * 55)

df_dirty['total_sales'] = (
    df_dirty['quantity'] * df_dirty['unit_price'] * (1 - df_dirty['discount'])
).round(2)

df_dirty['profit_margin_pct'] = (
    (df_dirty['profit'] / df_dirty['total_sales'].replace(0, np.nan)) * 100
).round(2)

df_dirty['profit_margin_pct'] = df_dirty['profit_margin_pct'].fillna(0)

print("✅ total_sales = quantity × unit_price × (1 - discount)")
print("✅ profit_margin_pct = (profit / total_sales) × 100")

# ── STEP 10: Final summary ────────────────────────────────────
print("\n" + "─" * 55)
print("FINAL CLEANED DATASET SUMMARY")
print("─" * 55)
print(f"   Total Rows    : {df_dirty.shape[0]}")
print(f"   Total Columns : {df_dirty.shape[1]}")
print(f"   Missing Values: {df_dirty.isnull().sum().sum()}")
print(f"   Date Range    : {df_dirty['order_date'].min().date()} → {df_dirty['order_date'].max().date()}")
print(f"   Total Sales   : ₹{df_dirty['total_sales'].sum():,.2f}")
print(f"   Total Profit  : ₹{df_dirty['profit'].sum():,.2f}")
print(f"   Unique Customers : {df_dirty['customer_id'].nunique()}")
print(f"   Unique Products  : {df_dirty['product_id'].nunique()}")

# ── Save cleaned data ─────────────────────────────────────────
cleaned_path = os.path.join(base_dir, "data", "sales_data_cleaned.csv")
df_dirty.to_csv(cleaned_path, index=False)
print(f"\n✅ Cleaned data saved → data/sales_data_cleaned.csv")
print("=" * 55)
print("  DATA CLEANING COMPLETE!")
print("=" * 55)
