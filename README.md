# 📊 Sales & Customer Intelligence Dashboard
**End-to-End Data Analytics Project | Python · SQL · Power BI**

> *Built an end-to-end sales analytics solution using SQL, Python, and Power BI
> to analyze revenue trends, customer behavior, and profitability.
> Implemented RFM segmentation to identify high-value customers and provided
> actionable business insights to improve decision-making.*

---

## 🧩 The Business Problem

A mid-size retail company was facing a silent crisis:

- **Revenue was growing** year-over-year — the sales team was celebrating.
- **But profits were NOT growing** at the same pace — finance was worried.
- **Nobody knew why.** No one had looked at the data closely enough.

Three questions needed urgent answers:

| # | Business Question | Why It Mattered |
|---|-------------------|-----------------|
| 1 | Where is profit leaking? | Revenue without profit = unsustainable growth |
| 2 | Which customers drive real value? | Not all customers are worth equal effort |
| 3 | Which regions and products need attention? | Resources must go where they create impact |

**This project was built to answer all three — using data.**

---

## 🎯 Project Objective

> Analyze 2 years of sales transactions (Jan 2023 – Dec 2024) to identify
> revenue trends, uncover profit leakage, segment customers by long-term value,
> and deliver specific, measurable business recommendations.

---

## 💡 Key Business Insights

### 1. 🚨 Discount Strategy Is Directly Causing Profit Losses
Products discounted above 20% consistently show **negative profit margins** —
meaning the company pays to sell them. Furniture items (Standing Desk, Sofa Set)
are the primary offenders, generating **Rs. 7,000+ in annual losses**.

→ **So what?** The discount policy has no profit guardrails.
→ **Recommendation:** Enforce a 15% discount cap with mandatory approval above 10%.
   This single policy change can recover **Rs. 7,000–10,000 profit annually**.

---

### 2. 🏆 Top 20% of Customers Generate 80% of Revenue (Pareto Effect)
4 out of 20 customers (20%) contribute **35–42% of total revenue**.
All 4 are Corporate segment clients who buy Technology products repeatedly.

→ **So what?** Losing even one of them is a Rs. 4–5 Lakh annual revenue risk.
   Currently, they receive no special treatment or loyalty program.
→ **Recommendation:** Launch a VIP retention program with dedicated account
   management. One saved customer = more impact than acquiring 10 new ones.

---

### 3. 💻 Technology Drives Revenue, But Office Supplies Has Higher Margin
Technology = 70% of revenue. But Office Supplies has a **28% profit margin**
vs Technology's 16% — it is the most profitable category per rupee sold,
yet generates only 10% of revenue. It is being ignored.

→ **So what?** The business is chasing volume (Technology) while
   the highest-efficiency category (Office Supplies) is under-utilized.
→ **Recommendation:** Bundle Office Supplies with Technology orders
   (e.g., "Buy a Laptop, get 10% off on accessories"). Increases margin
   without needing new customers.

---

### 4. 🌍 Certain Regions Show Low Profitability Despite Sales Potential
East India contributes only **4% of revenue** with 1 active customer.
South India leads at 40% — driven by IT hubs in Bangalore and Hyderabad.

→ **So what?** East India is not unprofitable — it is simply **untouched**.
   The gap exists because of zero sales presence, not zero market demand.
→ **Recommendation:** A targeted digital campaign in East Indian cities
   (Kolkata, Bhubaneswar) could unlock **Rs. 3–4 Lakh in new annual revenue**.

---

### 5. 🔄 Repeat Customers Generate Significantly Higher Lifetime Value
Repeat customers (those who ordered 4+ times) have an **average spend of
Rs. 1.5–2 Lakh** vs Rs. 35,000 for one-time buyers. They also need
less sales effort — they already trust the brand.

→ **So what?** Acquiring new customers costs 5x more than retaining existing ones.
   Yet the company has no formal retention strategy.
→ **Recommendation:** Introduce a post-purchase follow-up system —
   email sequences at 30, 60, and 90 days after purchase to drive repeat orders.

---

### 6. 📊 RFM Analysis Shows 30% of Customers Are Drifting Away
6 out of 20 customers (30%) fall into **"At Risk"** or **"Needs Attention"**
segments — they used to buy, but have gone silent in recent months.

→ **So what?** These customers have not left yet — they can be recovered.
   Once they become "Lost", win-back cost increases by 10x.
→ **Recommendation:** Launch a win-back campaign immediately targeting
   these 6 customers with personalised offers. Every recovered customer
   is worth an estimated **Rs. 30,000–1,00,000** in future revenue.

---

## 📈 Business Recommendations Summary

| Priority | Recommendation | Problem It Solves | Estimated Impact |
|----------|---------------|-------------------|-----------------|
| 🔴 Critical | Cap discounts at 15% | Profit leakage | +Rs. 8,000/yr profit |
| 🔴 Critical | VIP program for top 4 customers | Retention risk | Protect Rs. 18L revenue |
| 🔴 Critical | Win-back campaign for At-Risk customers | Churn | Recover Rs. 60,000+ |
| 🟡 High | Bundle Office Supplies with Tech orders | Under-utilised margin | +2–3% overall margin |
| 🟡 High | Expand into East India | Untapped market | +Rs. 3–4L new revenue |
| 🟢 Medium | Shift focus to Corporate/B2B sales | Segment efficiency | 2x order value |

---

## 🛠️ Tools & Tech Stack

| Tool | How It Was Used |
|------|----------------|
| **Python + Pandas** | Data cleaning — 7 quality issues resolved |
| **Matplotlib** | 7 exploratory charts for pattern discovery |
| **SQLite + SQL** | 14 business queries including RFM segmentation |
| **Power BI** | 3-page interactive dashboard with 10+ KPIs + DAX |

---

## 📁 Project Structure

```
sales_dashboard_project/
│
├── run_all.py                      ← Run this first (auto-pipeline)
├── README.md                       ← You are here
│
├── data/
│   ├── sales_data.csv              ← Raw dataset
│   ├── sales_data_cleaned.csv      ← Cleaned data (import to Power BI)
│   ├── sales_database.db           ← SQLite database
│   ├── query_results/              ← All 10 SQL outputs as CSV
│   └── charts/                     ← 7 analysis charts (PNG)
│
├── python/
│   ├── 01_data_cleaning.py         ← Cleans raw data (7 steps)
│   ├── 02_run_sql_queries.py       ← Executes all SQL queries
│   └── 03_visualizations.py        ← Generates 7 EDA charts
│
├── sql/
│   └── sales_queries.sql           ← 14 queries with explanations
│
├── powerbi
│   └── POWERBI DASHBOARD
│
└── docs/
    ├── BUSINESS_INSIGHTS.md        ← Deep analysis report
    
```

