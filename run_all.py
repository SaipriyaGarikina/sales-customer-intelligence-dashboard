# ============================================================
#  MASTER RUNNER — Run This First!
#  Project: Sales & Customer Intelligence Dashboard
# ============================================================
# HOW TO RUN:
#   Open terminal/command prompt
#   cd sales_dashboard_project
#   python run_all.py
# ============================================================

import subprocess
import sys
import os

print("=" * 60)
print("  SALES & CUSTOMER INTELLIGENCE DASHBOARD")
print("  Complete Project Pipeline")
print("=" * 60)

# ── Step 0: Install required packages ────────────────────────
print("\n[0] Installing required Python packages...")
packages = ["pandas", "numpy", "matplotlib", "openpyxl"]
for pkg in packages:
    subprocess.run([sys.executable, "-m", "pip", "install", pkg, "-q"], check=False)
print("    ✅ All packages ready")

# ── Step 1: Data Cleaning ─────────────────────────────────────
print("\n[1] Running data cleaning...")
result = subprocess.run(
    [sys.executable, "python/01_data_cleaning.py"],
    capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))
)
if result.returncode == 0:
    print("    ✅ Data cleaning complete!")
else:
    print("    ❌ Error in data cleaning:")
    print(result.stderr[-500:])

# ── Step 2: SQL Queries ───────────────────────────────────────
print("\n[2] Running SQL queries...")
result = subprocess.run(
    [sys.executable, "python/02_run_sql_queries.py"],
    capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))
)
if result.returncode == 0:
    print("    ✅ All SQL queries executed and saved!")
else:
    print("    ❌ Error in SQL queries:")
    print(result.stderr[-500:])

# ── Step 3: Visualizations ────────────────────────────────────
print("\n[3] Generating charts...")
result = subprocess.run(
    [sys.executable, "python/03_visualizations.py"],
    capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__))
)
if result.returncode == 0:
    print("    ✅ All charts generated!")
else:
    print("    ❌ Error in visualizations:")
    print(result.stderr[-500:])

# ── Final output summary ──────────────────────────────────────
print("\n" + "=" * 60)
print("  PROJECT SETUP COMPLETE!")
print("=" * 60)
print("""
  📁 FILES GENERATED:
  ├── data/
  │   ├── sales_data.csv              ← Raw dataset
  │   ├── sales_data_cleaned.csv      ← Cleaned dataset (use in Power BI)
  │   ├── sales_database.db           ← SQLite database
  │   ├── query_results/              ← All 10 SQL query outputs as CSV
  │   └── charts/                     ← 7 analysis charts (PNG)
  │
  ├── sql/
  │   └── sales_queries.sql           ← All 14 SQL queries
  │
  ├── powerbi_guide/
  │   └── POWERBI_GUIDE.md            ← Step-by-step Power BI instructions
  │
  └── docs/
      └── INTERVIEW_GUIDE.md          ← Interview Q&A + project intro

  🚀 NEXT STEPS:
  1. Open Power BI Desktop
  2. Import: data/sales_data_cleaned.csv
  3. Follow: powerbi_guide/POWERBI_GUIDE.md
  4. Study: docs/INTERVIEW_GUIDE.md before interviews

  🎯 Good luck Priya! You've got this! 💪
""")
