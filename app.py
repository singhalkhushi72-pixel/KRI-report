"""
Business KPI Dashboard
--------------------------------
A Streamlit dashboard for tracking Revenue, Profit, Customer Growth,
and Monthly Trends with interactive filters and Plotly charts.

Run with:
    streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Business KPI Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -----------------------------
# Helper Functions
# -----------------------------

def guess_col(candidates, columns, fallback=0):
    for c in candidates:
        if c in columns:
            return columns.index(c)
    return fallback


@st.cache_data
def load_default_data():
    return pd.read_csv("data/sample_business_data.csv")


def compute_kpis(df, date_col, revenue_col, cost_col, new_customers_col):
    df = df.copy()
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    df = df.dropna(subset=[date_col])

    for col in [revenue_col, cost_col, new_customers_col]:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)

    df["Profit"] = df[revenue_col] - df[cost_col]
    df["Profit Margin %"] = (df["Profit"] / df[revenue_col].replace(0, pd.NA)) * 100
    df["Month"] = df[date_col].dt.to_period("M").astype(str)

    return df


# -----------------------------
# Sidebar — Data Input
# -----------------------------
st.sidebar.title("📈 Business KPI Dashboard")
st.sidebar.markdown("Upload your own business data CSV, or explore the sample dataset.")

uploaded_file = st.sidebar.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df_raw = pd.read_csv(uploaded_file)
    st.sidebar.success(f"Loaded {len(df_raw)} rows from uploaded file.")
else:
    df_raw = load_default_data()
    st.sidebar.info("Using sample dataset. Upload your own CSV to replace it.")

st.sidebar.markdown("---")

# -----------------------------
# Sidebar — Column Mapping
# -----------------------------
all_columns = df_raw.columns.tolist()

st.sidebar.subheader("Column Mapping")

date_col = st.sidebar.selectbox(
    "Date column", options=all_columns, index=guess_col(["Date"], all_columns)
)
region_col = st.sidebar.selectbox(
    "Region column", options=all_columns, index=guess_col(["Region"], all_columns)
)
product_col = st.sidebar.selectbox(
    "Product / Category column", options=all_columns,
    index=guess_col(["Product", "Category"], all_columns),
)
revenue_col = st.sidebar.selectbox(
    "Revenue column", options=all_columns, index=guess_col(["Revenue", "Sales"], all_columns)
)
cost_col = st.sidebar.selectbox(
    "Cost / Expenses column", options=all_columns,
    index=guess_col(["Cost", "Expenses"], all_columns),
)
new_customers_col = st.sidebar.selectbox(
    "New Customers column", options=all_columns,
    index=guess_col(["New_Customers", "New Customers"], all_columns),
)

st.sidebar.markdown("---")

# -----------------------------
# Process Data
# -----------------------------
try:
    processed_df = compute_kpis(df_raw, date_col, revenue_col, cost_col, new_customers_col)
except Exception as e:
    st.error(f"Couldn't process this data with the selected columns: {e}")
    st.stop()

if processed_df.empty:
    st.warning("No valid rows found after parsing dates. Please check your Date column.")
    st.stop()

# -----------------------------
# Sidebar — Filters
# -----------------------------
st.sidebar.subheader("Filters")

min_date = processed_df[date_col].min().date()
max_date = processed_df[date_col].max().date()
selected_range = st.sidebar.date_input(
    "Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date
)

regions = ["All"] + sorted(processed_df[region_col].dropna().unique().tolist())
selected_region = st.sidebar.selectbox("Region", regions)

products = ["All"] + sorted(processed_df[product_col].dropna().unique().tolist())
selected_product = st.sidebar.selectbox("Product / Category", products)

filtered_df = processed_df.copy()

if isinstance(selected_range, tuple) and len(selected_range) == 2:
    start_date, end_date = selected_range
    filtered_df = filtered_df[
        (filtered_df[date_col].dt.date >= start_date) & (filtered_df[date_col].dt.date <= end_date)
    ]

if selected_region != "All":
    filtered_df = filtered_df[filtered_df[region_col] == selected_region]
if selected_product != "All":
    filtered_df = filtered_df[filtered_df[product_col] == selected_product]

st.sidebar.markdown("---")
st.sidebar.caption(f"Last refreshed: {datetime.now().strftime('%Y-%m-%d %H:%M')}")

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# -----------------------------
# Header + KPI Cards
# -----------------------------
st.title("📈 Business KPI Dashboard")
st.markdown("Track **Revenue**, **Profit**, **Customer Growth**, and **Monthly Trends** at a glance.")

total_revenue = filtered_df[revenue_col].sum()
total_cost = filtered_df[cost_col].sum()
total_profit = filtered_df["Profit"].sum()
overall_margin = (total_profit / total_revenue * 100) if total_revenue else 0
total_new_customers = filtered_df[new_customers_col].sum()

# Customer growth rate: compare first vs last month's new customers
monthly_customers = filtered_df.groupby("Month")[new_customers_col].sum().sort_index()
if len(monthly_customers) >= 2 and monthly_customers.iloc[0] > 0:
    growth_rate = ((monthly_customers.iloc[-1] - monthly_customers.iloc[0]) / monthly_customers.iloc[0]) * 100
else:
    growth_rate = 0

kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)
kpi1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
kpi2.metric("Total Profit", f"₹{total_profit:,.0f}")
kpi3.metric("Profit Margin", f"{overall_margin:.1f}%")
kpi4.metric("New Customers", f"{int(total_new_customers):,}")
kpi5.metric("Customer Growth Rate", f"{growth_rate:+.1f}%")

st.markdown("---")

# -----------------------------
# Monthly Trends: Revenue & Profit
# -----------------------------
st.subheader("📊 Monthly Revenue & Profit Trends")

monthly_summary = filtered_df.groupby("Month").agg(
    Revenue=(revenue_col, "sum"),
    Cost=(cost_col, "sum"),
    Profit=("Profit", "sum"),
).reset_index().sort_values("Month")

fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(
    x=monthly_summary["Month"], y=monthly_summary["Revenue"],
    mode="lines+markers", name="Revenue", line=dict(color="#3498db", width=3),
))
fig_trend.add_trace(go.Scatter(
    x=monthly_summary["Month"], y=monthly_summary["Profit"],
    mode="lines+markers", name="Profit", line=dict(color="#2ecc71", width=3),
))
fig_trend.add_trace(go.Bar(
    x=monthly_summary["Month"], y=monthly_summary["Cost"],
    name="Cost", marker_color="#e74c3c", opacity=0.4,
))
fig_trend.update_layout(
    xaxis_title="Month", yaxis_title="Amount (₹)",
    hovermode="x unified", barmode="overlay",
)
st.plotly_chart(fig_trend, use_container_width=True)

st.markdown("---")

# -----------------------------
# Revenue KPI + Profit KPI breakdowns
# -----------------------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("💰 Revenue by Region")
    region_revenue = filtered_df.groupby(region_col)[revenue_col].sum().reset_index().sort_values(
        by=revenue_col, ascending=False
    )
    fig_region_rev = px.bar(
        region_revenue, x=region_col, y=revenue_col,
        color=revenue_col, color_continuous_scale="Blues",
    )
    st.plotly_chart(fig_region_rev, use_container_width=True)

with col2:
    st.subheader("📦 Revenue by Product / Category")
    product_revenue = filtered_df.groupby(product_col)[revenue_col].sum().reset_index().sort_values(
        by=revenue_col, ascending=False
    )
    fig_product_rev = px.pie(
        product_revenue, names=product_col, values=revenue_col, hole=0.4,
    )
    fig_product_rev.update_traces(textinfo="percent+label")
    st.plotly_chart(fig_product_rev, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    st.subheader("💹 Profit Margin % by Month")
    margin_trend = filtered_df.groupby("Month").apply(
        lambda g: (g["Profit"].sum() / g[revenue_col].sum() * 100) if g[revenue_col].sum() else 0,
        include_groups=False,
    ).reset_index(name="Profit Margin %").sort_values("Month")
    fig_margin = px.line(
        margin_trend, x="Month", y="Profit Margin %", markers=True,
        color_discrete_sequence=["#9b59b6"],
    )
    st.plotly_chart(fig_margin, use_container_width=True)

with col4:
    st.subheader("🏆 Profit by Region")
    region_profit = filtered_df.groupby(region_col)["Profit"].sum().reset_index().sort_values(
        by="Profit", ascending=False
    )
    fig_region_profit = px.bar(
        region_profit, x=region_col, y="Profit",
        color="Profit", color_continuous_scale="Greens",
    )
    st.plotly_chart(fig_region_profit, use_container_width=True)

st.markdown("---")

# -----------------------------
# Customer Growth
# -----------------------------
st.subheader("👥 Customer Growth")
col5, col6 = st.columns(2)

customer_monthly = filtered_df.groupby("Month")[new_customers_col].sum().reset_index().sort_values("Month")
customer_monthly["Cumulative Customers"] = customer_monthly[new_customers_col].cumsum()

with col5:
    fig_new_customers = px.bar(
        customer_monthly, x="Month", y=new_customers_col,
        title="New Customers per Month", color_discrete_sequence=["#f39c12"],
    )
    st.plotly_chart(fig_new_customers, use_container_width=True)

with col6:
    fig_cumulative = px.area(
        customer_monthly, x="Month", y="Cumulative Customers",
        title="Cumulative Customer Growth", color_discrete_sequence=["#1abc9c"],
    )
    st.plotly_chart(fig_cumulative, use_container_width=True)

st.markdown("---")

# -----------------------------
# Full Data Table
# -----------------------------
st.subheader("📋 Full Business Data")
display_cols = [date_col, region_col, product_col, revenue_col, cost_col, "Profit", "Profit Margin %", new_customers_col]
st.dataframe(
    filtered_df[display_cols].sort_values(by=date_col, ascending=False),
    use_container_width=True,
)

# -----------------------------
# Download processed data
# -----------------------------
csv_download = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    label="⬇️ Download KPI Report as CSV",
    data=csv_download,
    file_name="business_kpi_report.csv",
    mime="text/csv",
)
