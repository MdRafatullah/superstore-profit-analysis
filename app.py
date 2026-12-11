"""Superstore Profit Analysis: Streamlit dashboard.
Run locally:  streamlit run app.py
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Superstore Profit Analysis", page_icon="📊", layout="wide")

GAIN, LOSS, NAVY, GREY = "#3b5b7a", "#d1242f", "#0f1b2d", "#9aa8b8"
DATA = Path(__file__).parent / "data" / "Sample_-_Superstore.csv"
BANDS = ["0%", "1-10%", "11-20%", "21-30%", "31-40%", "41-50%", "50%+"]


@st.cache_data
def load():
    df = pd.read_csv(DATA, encoding="latin1")
    df["Order Date"] = pd.to_datetime(df["Order Date"], format="%m/%d/%Y")
    df["Year"] = df["Order Date"].dt.year.astype(str)
    df["Month"] = df["Order Date"].dt.to_period("M").dt.to_timestamp()
    df["Band"] = pd.cut(df["Discount"], [-0.01, 0, 0.1, 0.2, 0.3, 0.4, 0.5, 1], labels=BANDS)
    df["Group"] = (df["Discount"] >= 0.3).map({True: "30%+ discount", False: "Under 30%"})
    return df


def money(n):
    a, s = abs(n), "-" if n < 0 else ""
    if a >= 1e6:
        return f"{s}${a / 1e6:.2f}M"
    return f"{s}${a / 1e3:,.0f}K" if a >= 1e3 else f"{s}${a:,.0f}"


def style(fig, title, height=380):
    fig.update_layout(title=title, title_font_size=16, template="plotly_white", height=height,
                      margin=dict(l=10, r=10, t=50, b=10), font_color=NAVY, legend_title_text="")
    return fig


def hbar(series, title, xlabel):
    fig = go.Figure(go.Bar(x=series.values, y=series.index, orientation="h",
                           marker_color=[LOSS if v < 0 else GAIN for v in series.values]))
    fig.update_yaxes(autorange="reversed")
    fig.update_layout(xaxis_title=xlabel)
    return style(fig, title)


df = load()

# ---------------- Filters (left sidebar) ----------------
FILTERS = {k: sorted(df[k].unique()) for k in ["Year", "Region", "Category", "Segment"]}


def reset():
    for k in FILTERS:
        st.session_state[k] = []
    st.session_state["disc"] = (0, 80)


for k in FILTERS:
    st.session_state.setdefault(k, [])
st.session_state.setdefault("disc", (0, 80))

with st.sidebar:
    st.header("Filters")
    st.caption("Click buttons to filter. Leave a group empty to include everything.")
    for k, options in FILTERS.items():
        st.pills(k, options, selection_mode="multi", key=k)
    st.slider("Discount range", 0, 80, step=5, format="%d%%", key="disc")
    st.button("Reset filters", on_click=reset)

d = df
for k in FILTERS:
    if st.session_state[k]:
        d = d[d[k].isin(st.session_state[k])]
lo, hi = st.session_state["disc"]
d = d[d["Discount"].between(lo / 100 - 1e-9, hi / 100 + 1e-9)]

# ---------------- Header and KPIs ----------------
st.title("Where Superstore loses money")
st.write("9,994 order lines, 2014–2017. Use the filters on the left and every number and chart updates.")

if d.empty:
    st.warning("No orders match these filters. Select Reset filters.")
    st.stop()

sales, profit = d["Sales"].sum(), d["Profit"].sum()
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Sales", money(sales))
k2.metric("Profit", money(profit))
k3.metric("Profit margin", f"{profit / sales * 100:.1f}%")
k4.metric("Order lines", f"{len(d):,}")
k5.metric("Profit on 30%+ discounts", money(d.loc[d["Discount"] >= 0.3, "Profit"].sum()))

tab1, tab2, tab3 = st.tabs(["Problem 1: Discounts", "Problem 2: Products and states", "Trend over time"])

# ---------------- Problem 1: discounts ----------------
with tab1:
    st.caption("Profit turns negative once the discount passes about 20%. Lower the discount slider to see profit without the deepest discounts.")
    c1, c2 = st.columns(2)
    band = d.groupby("Band", observed=True).agg(S=("Sales", "sum"), P=("Profit", "sum"))
    margin = (band["P"] / band["S"] * 100).round(1)
    fig = go.Figure(go.Bar(x=margin.index.astype(str), y=margin.values, text=[f"{m}%" for m in margin.values],
                           textposition="outside", marker_color=[LOSS if v < 0 else GAIN for v in margin.values]))
    fig.update_layout(yaxis_title="Profit margin (%)", xaxis_title="Discount")
    c1.plotly_chart(style(fig, "Bar chart: profit margin by discount band"))

    fig = px.histogram(d, x="Discount", color="Group", nbins=16,
                       color_discrete_map={"30%+ discount": LOSS, "Under 30%": GAIN})
    fig.update_layout(xaxis_tickformat=".0%", yaxis_title="Order lines", xaxis_title="Discount")
    c2.plotly_chart(style(fig, "Histogram: how discounts are spread"))

    cat_disc = d.groupby(["Category", "Group"], as_index=False)["Profit"].sum()
    cat_disc["Label"] = cat_disc["Profit"].map(money)
    fig = px.bar(cat_disc, x="Category", y="Profit", color="Group", barmode="group", text="Label",
                 color_discrete_map={"30%+ discount": LOSS, "Under 30%": GAIN},
                 category_orders={"Group": ["Under 30%", "30%+ discount"]})
    fig.add_hline(y=0, line_dash="dash", line_color="#777")
    fig.update_traces(textposition="outside", cliponaxis=False)
    fig.update_layout(yaxis_title="Total profit ($)", xaxis_title="")
    st.plotly_chart(style(fig, "Grouped bar chart: total profit by category (under 30% vs 30%+ discount)", 430))
    st.caption("Every category earns strong profit under 30% discount (blue) and loses money on 30%+ discounts (red).")

# ---------------- Problem 2: products and states ----------------
with tab2:
    st.caption("Select Furniture in the Category filter to see Tables and Bookcases lose money, and the states that lose the most.")
    c1, c2 = st.columns(2)
    sub = d.groupby("Sub-Category")["Profit"].sum().sort_values().round(0)
    c1.plotly_chart(hbar(sub, "Bar chart: profit by sub-category", "Profit ($)"))
    states = d.groupby("State")["Profit"].sum().sort_values().head(10).round(0)
    c2.plotly_chart(hbar(states, "Bar chart: 10 least profitable states", "Profit ($)"))

    cat = d.groupby("Category", as_index=False)[["Sales", "Profit"]].sum()
    cat["Margin"] = cat["Profit"].div(cat["Sales"]).mul(100).fillna(0).round(1)
    fig = go.Figure([
        go.Bar(name="Sales", x=cat["Category"], y=cat["Sales"], marker_color=GREY,
               text=[money(v) for v in cat["Sales"]], textposition="outside"),
        go.Bar(name="Profit", x=cat["Category"], y=cat["Profit"],
               marker_color=[LOSS if v < 0 else GAIN for v in cat["Profit"]],
               text=[f"{money(p)} ({m:.1f}%)" for p, m in zip(cat["Profit"], cat["Margin"])],
               textposition="outside"),
    ])
    fig.add_hline(y=0, line_dash="dash", line_color="#777")
    fig.update_traces(cliponaxis=False)
    fig.update_layout(barmode="group", yaxis_title="Dollars ($)", xaxis_title="")
    st.plotly_chart(style(fig, "Grouped bar chart: sales vs profit by category", 430))
    st.caption("All three categories generate similar sales, but Furniture keeps far less as profit (with profit margin shown on each bar).")

# ---------------- Trend ----------------
with tab3:
    monthly = d.groupby("Month")[["Sales", "Profit"]].sum().reset_index()
    fig = px.line(monthly, x="Month", y=["Sales", "Profit"], markers=True,
                  color_discrete_map={"Sales": GREY, "Profit": GAIN})
    fig.update_layout(yaxis_title="Dollars", xaxis_title="")
    st.plotly_chart(style(fig, "Line chart: monthly sales and profit", 440))

st.caption("Source: Sample – Superstore dataset (Kaggle). Built with Python, pandas, Plotly and Streamlit.")
