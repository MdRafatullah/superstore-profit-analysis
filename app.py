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

    fig = px.scatter(d, x="Discount", y="Profit", color="Category", opacity=0.55,
                     color_discrete_sequence=[GAIN, LOSS, GREY])
    fig.add_hline(y=0, line_dash="dash", line_color="#777")
    fig.update_layout(xaxis_tickformat=".0%", yaxis_title="Profit per order line ($)")
    st.plotly_chart(style(fig, "Scatter plot: discount vs profit", 440))

# ---------------- Problem 2: products and states ----------------
with tab2:
    st.caption("Select Furniture in the Category filter to see Tables and Bookcases lose money, and the states that lose the most.")
    c1, c2 = st.columns(2)
    sub = d.groupby("Sub-Category")["Profit"].sum().sort_values().round(0)
    c1.plotly_chart(hbar(sub, "Bar chart: profit by sub-category", "Profit ($)"))
    states = d.groupby("State")["Profit"].sum().sort_values().head(10).round(0)
    c2.plotly_chart(hbar(states, "Bar chart: 10 least profitable states", "Profit ($)"))

    fig = px.box(d, x="Category", y="Profit", color="Category", points="outliers",
                 color_discrete_sequence=[GAIN, LOSS, GREY])
    q_lo, q_hi = d["Profit"].quantile([0.01, 0.99])
    fig.update_yaxes(range=[q_lo, q_hi], title="Profit per order line ($)")
    fig.update_layout(showlegend=False)
    st.plotly_chart(style(fig, "Box plot: profit spread by category", 420))
    st.caption("The vertical axis shows the middle 98% of order lines so that a few extreme values do not flatten the boxes.")

# ---------------- Trend ----------------
with tab3:
    monthly = d.groupby("Month")[["Sales", "Profit"]].sum().reset_index()
    fig = px.line(monthly, x="Month", y=["Sales", "Profit"], markers=True,
                  color_discrete_map={"Sales": GREY, "Profit": GAIN})
    fig.update_layout(yaxis_title="Dollars", xaxis_title="")
    st.plotly_chart(style(fig, "Line chart: monthly sales and profit", 440))

st.caption("Source: Sample – Superstore dataset (Kaggle). Built with Python, pandas, Plotly and Streamlit.")
