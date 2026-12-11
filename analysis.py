"""Superstore portfolio project: two business problems solved with pandas.
Run:  python analysis.py   ->  charts/*.png, data.json, dashboard.html
"""
import json, pathlib
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).parent
(ROOT / "charts").mkdir(exist_ok=True)
df = pd.read_csv(ROOT / "data" / "Sample_-_Superstore.csv", encoding="latin1")
df["Year"] = pd.to_datetime(df["Order Date"]).dt.year
df["Margin"] = df.Profit / df.Sales
HI = df.Discount >= 0.30  # "deep discount" = 30% or more

def summarize(g):
    t = g.agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"), Lines=("Row ID", "count"))
    t["MarginPct"] = t.Profit / t.Sales * 100
    return t.round(1)

# ---- Problem 1: how much profit do deep discounts destroy? ----
bands = pd.cut(df.Discount, [-.01, 0, .1, .2, .3, .4, .5, 1],
               labels=["0%", "1-10%", "11-20%", "21-30%", "31-40%", "41-50%", "50%+"])
p1_bands = summarize(df.groupby(bands, observed=True))
p1_region = df[HI].groupby("Region").Profit.sum().sort_values().round(0)
p1_kpi = dict(lines=int(HI.sum()), share=round(HI.mean() * 100, 1),
              profit=round(df[HI].Profit.sum()), total_profit=round(df.Profit.sum()))

# ---- Problem 2: which products/states sell a lot but lose money? ----
p2_sub = summarize(df.groupby("Sub-Category")).sort_values("Profit")
p2_cat = summarize(df.groupby("Category"))
states = summarize(df.groupby("State")).sort_values("Profit")
p2_states = states.head(10)
tables = df[df["Sub-Category"] == "Tables"]
p2_tables = dict(deep=round(tables[tables.Discount >= .3].Profit.sum()),
                 other=round(tables[tables.Discount < .3].Profit.sum()))
yearly = summarize(df.groupby("Year"))

# ---- Charts (PNG for the GitHub README) ----
def bar(series, title, fname, xlabel):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(series.index.astype(str), series.values,
            color=["#c0392b" if v < 0 else "#1f7a8c" for v in series.values])
    ax.set_title(title, loc="left", fontweight="bold"); ax.set_xlabel(xlabel)
    ax.axvline(0, color="#444", lw=.8); fig.tight_layout()
    fig.savefig(ROOT / "charts" / fname, dpi=130); plt.close(fig)

bar(p1_bands.MarginPct, "Profit margin by discount band", "1_margin_by_discount.png", "Margin %")
bar(p1_region, "Profit on 30%+ discount lines, by region", "2_deep_discount_by_region.png", "Profit ($)")
bar(p2_sub.Profit, "Profit by sub-category", "3_profit_by_subcategory.png", "Profit ($)")
bar(p2_states.Profit, "10 least profitable states", "4_worst_states.png", "Profit ($)")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.plot(yearly.index, yearly.Sales, marker="o", label="Sales")
ax.plot(yearly.index, yearly.Profit, marker="o", label="Profit")
ax.set_xticks(yearly.index); ax.legend(); ax.set_title("Sales and profit by year", loc="left", fontweight="bold")
fig.tight_layout(); fig.savefig(ROOT / "charts" / "5_yearly_trend.png", dpi=130); plt.close(fig)

# ---- Data for the web dashboard ----
data = dict(
    kpi=dict(sales=round(df.Sales.sum()), profit=p1_kpi["total_profit"],
             margin=round(df.Profit.sum() / df.Sales.sum() * 100, 1), **{"deep_" + k: v for k, v in p1_kpi.items() if k != "total_profit"}),
    bands=dict(labels=list(p1_bands.index.astype(str)), margin=p1_bands.MarginPct.tolist()),
    region=dict(labels=list(p1_region.index), profit=p1_region.tolist()),
    sub=dict(labels=list(p2_sub.index), profit=p2_sub.Profit.round(0).tolist()),
    states=dict(labels=list(p2_states.index), profit=p2_states.Profit.round(0).tolist()),
    year=dict(labels=[str(y) for y in yearly.index], sales=yearly.Sales.round(0).tolist(), profit=yearly.Profit.round(0).tolist()),
    furniture=dict(sales=round(p2_cat.loc["Furniture", "Sales"]), profit=round(p2_cat.loc["Furniture", "Profit"]),
                   margin=round(p2_cat.loc["Furniture", "MarginPct"], 1)),
    tables=p2_tables,
)
(ROOT / "data.json").write_text(json.dumps(data, indent=1))
print(json.dumps(data["kpi"]))
