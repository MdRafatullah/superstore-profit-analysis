# Superstore Profit Analysis (Python Portfolio Project)

**Course:** Data Analytics | **Dataset:** [Sample – Superstore (Kaggle)](PASTE_KAGGLE_LINK_HERE) | **Live dashboard:** [Superstore Profit Analysis (Streamlit)](https://mdrafatullah-superstore-profit-analysis-app-t7ghoo.streamlit.app/)

Superstore has 9,994 order lines (2014–2017), $2.30M in sales and $286K in profit (12.5% margin). This project answers two business questions with Python (pandas, Plotly) and shares the findings in an interactive Streamlit dashboard. Filters on the left cover year, region, category, segment and discount range.

## Problem 1: How much profit do deep discounts destroy?
- Margin is **29.5%** with no discount and **–119%** on discounts above 50%. Profit turns negative above about 20%.
- Order lines discounted **30% or more** are 14% of all lines (1,393) but lost **$135K**, almost half of total profit.
- Charts: bar (margin by discount band), histogram (discount spread), grouped bar (total profit by category: under 30% vs 30%+ discount).

## Problem 2: Which products and states sell well but lose money?
- **Furniture** has $742K in sales but only a **2.5% margin**. Tables (–$17.7K) and Bookcases (–$3.5K) lose money.
- Tables discounted 30%+ lost $30.7K, while all other Tables sales made +$13.0K.
- Texas, Ohio, Pennsylvania and Illinois are the four least profitable states.
- Charts: bar (sub-category and state profit), grouped bar (sales vs profit by category), line (monthly trend).

## Recommendations
1. Cap discounts at 20%, or require approval above that.
2. Reprice Tables and Bookcases, or stop discounting them.
3. Review pricing and discount rules in the loss-making states.

*Limitation:* removing deep discounts would not recover the full $135K, because some of those sales would not happen at a higher price.

## Run locally
```
pip install -r requirements.txt
streamlit run app.py
```
`python analysis.py` also saves static PNG versions of the charts to `charts/`.

## Deploy publicly (Streamlit Community Cloud)
1. Push this folder to a public GitHub repository (`app.py`, `requirements.txt`, `data/` and `.streamlit/` must be in the repo).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Select **Create app**, choose your repository and branch, and set the main file path to `app.py`.
4. Select **Deploy**. When it finishes you get a public link like `https://your-app-name.streamlit.app`.
