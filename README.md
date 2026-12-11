<div align="center">

# 📊 Superstore Profit Analysis

### Uncovering Hidden Profit Leaks Across Discounts, Products & Regions (2014–2017)

[![Live Streamlit Dashboard](https://img.shields.io/badge/Live_Dashboard-Streamlit_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://mdrafatullah-superstore-profit-analysis-app-t7ghoo.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-Interactive_Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

*An end-to-end Python data analytics portfolio project investigating **9,994 retail order lines** to pinpoint exactly where revenue grows while profit disappears — paired with a public interactive dashboard.*

</div>

---

## 🎯 Executive Snapshot

| 💰 Total Sales | 📈 Total Profit | ⚖️ Profit Margin | 🧾 Order Lines | 🚨 Profit on 30%+ Discounts |
| :---: | :---: | :---: | :---: | :---: |
| **$2.30M** | **$286K** | **12.5%** | **9,994** | **–$135K** |

> **🔗 Explore the Live Interactive Dashboard:** [**Superstore Profit Analysis (Streamlit)**](https://mdrafatullah-superstore-profit-analysis-app-t7ghoo.streamlit.app/)  
> Filter dynamically by **Year**, **Region**, **Category**, **Segment**, and **Discount Range** — every KPI card and chart updates in real time.

---

## 🔍 Problem 1: How Much Profit Do Deep Discounts Destroy?

Deep discounting is the single largest driver of profit leakage across the business:

- **Profit flips negative past ~20% discount:** Margin drops from **+29.5%** at `0%` discount to **–10.0%** at `21–30%` and collapses to **–119.2%** on discounts above `50%`.
- **14% of orders wipe out nearly half of total profit:** Just **1,393 order lines** discounted `30%+` generated **–$135.4K** in losses — compared against `$286.4K` in net company profit.
- **Losses concentrate in Central & East:** Deep-discount losses hit every region, led by **Central (–$52.4K)** and **East (–$42.1K)**, followed by **South (–$24.9K)** and **West (–$16.0K)**.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="charts/1_margin_by_discount.png" alt="Profit margin by discount band" width="100%" />
      <br /><sub><b>Margin by Discount Band:</b> Profitability turns sharply negative above 20%.</sub>
    </td>
    <td width="50%" align="center">
      <img src="charts/2_deep_discount_by_region.png" alt="Profit on 30%+ discount lines by region" width="100%" />
      <br /><sub><b>Regional Impact (30%+ Discounts):</b> Central and East absorb 70% of deep-discount losses.</sub>
    </td>
  </tr>
</table>

---

## 🪑 Problem 2: Which Products & States Sell Well Yet Lose Money?

High revenue does not guarantee profitability — several high-volume lines and states consistently drain margins:

- **Furniture sells heavily but barely profits:** Despite **$742K** in revenue (matching Office Supplies and Technology), Furniture delivers only a **2.5% profit margin** (`$18.5K` total profit).
- **Tables & Bookcases are the primary culprits:** **Tables (–$17.7K)**, **Bookcases (–$3.5K)**, and **Supplies (–$1.2K)** are the only loss-making sub-categories.
  - On **Tables** alone, orders discounted `30%+` lost **–$30.7K**, whereas all other Tables orders earned **+$13.0K**.
- **Geographic concentration of losses:** Four states account for the steepest state-level deficits — **Texas (–$25.7K)**, **Ohio (–$17.0K)**, **Pennsylvania (–$15.6K)**, and **Illinois (–$12.6K)**.

<table>
  <tr>
    <td width="50%" align="center">
      <img src="charts/3_profit_by_subcategory.png" alt="Profit by sub-category" width="100%" />
      <br /><sub><b>Profit by Sub-Category:</b> Copiers, Phones, and Accessories lead; Tables and Bookcases lag.</sub>
    </td>
    <td width="50%" align="center">
      <img src="charts/4_worst_states.png" alt="10 least profitable states" width="100%" />
      <br /><sub><b>10 Least Profitable States:</b> Texas, Ohio, Pennsylvania, and Illinois drive major regional drag.</sub>
    </td>
  </tr>
</table>

---

## 📅 Growth Trend Over Time (2014–2017)

While top-line sales expanded **+51%** over four years and profit nearly doubled (**+89%**), fixing discount discipline offers an immediate lever to lift overall margin above `12.5%`.

| Year | Sales | Profit | Profit Margin |
| :---: | :---: | :---: | :---: |
| **2014** | $484.2K | $49.5K | 10.2% |
| **2015** | $470.5K | $61.6K | 13.1% |
| **2016** | $609.2K | $81.8K | 13.4% |
| **2017** | $733.2K | $93.4K | 12.7% |

<p align="center">
  <img src="charts/5_yearly_trend.png" alt="Sales and profit by year" width="72%" />
</p>

---

## 💡 Strategic Recommendations

| Priority | Action | Why It Matters |
| :---: | :--- | :--- |
| **1️⃣** | **Cap standard discounts at 20%** (require manager approval above 20%) | Every discount band above 20% loses money; eliminating unchecked 30%+ discounts directly targets a **$135K** profit leak. |
| **2️⃣** | **Reprice or halt heavy discounting on Tables & Bookcases** | Tables turn profitable (**+$13.0K**) when kept below 30% discount, proving pricing policy — not demand — is the issue. |
| **3️⃣** | **Audit regional pricing rules in Texas, Ohio, Pennsylvania & Illinois** | These four states alone account for over **$70K** in combined losses driven by aggressive regional markdowns. |

> [!NOTE]
> **Analytical Limitation:** Removing deep discounts would not recover the full **$135K** in losses, because price-sensitive customers may buy less volume at higher prices. A controlled A/B pricing test in top loss-making states is recommended before a nationwide rollout.

---

## 🛠️ Interactive Dashboard & Tech Stack

- **Live Dashboard Features ([Open App ↗](https://mdrafatullah-superstore-profit-analysis-app-t7ghoo.streamlit.app/)):**
  - **Problem 1: Discounts** — Margin by discount band, discount distribution histogram, and grouped profit comparison by category (`Under 30%` vs `30%+`).
  - **Problem 2: Products & States** — Sub-category profit ranking, 10 least profitable states, and grouped Sales vs Profit comparison by category.
  - **Trend Over Time** — Monthly Sales & Profit trajectory with clean interactive tooltips.
- **Built With:** `Python` · `pandas` · `Plotly` · `Matplotlib` · `Streamlit` · **Dataset:** Sample – Superstore (Kaggle)
