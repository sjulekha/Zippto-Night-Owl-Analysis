
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="Zippto Night Owl Analysis",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl – Business Performance Dashboard")
st.caption("Business performance, night demand and profitability analysis")

# Load dataset
possible_files = [
    Path("data/Cleaned/cleaned_orders_mysql.csv"),
    Path("data/Cleaned/cleaned_orders.csv"),
    Path("cleaned_orders_mysql.csv"),
    Path("cleaned_orders.csv")
]

file_path = next((p for p in possible_files if p.exists()), None)

if file_path is None:
    st.error("Cleaned orders CSV not found. Please check the data/Cleaned folder in GitHub.")
    st.stop()

df = pd.read_csv(file_path)

# Prepare data
df["net_revenue"] = pd.to_numeric(df["net_revenue"], errors="coerce")
df["gmv"] = pd.to_numeric(df["gmv"], errors="coerce")
df["delivered_minutes"] = pd.to_numeric(df["delivered_minutes"], errors="coerce")
df["is_night"] = pd.to_numeric(df["is_night"], errors="coerce").fillna(0)

city_col = "city_clean" if "city_clean" in df.columns else "city"

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = sorted(df[city_col].dropna().unique())
selected_cities = st.sidebar.multiselect(
    "Select City",
    cities,
    default=cities
)

period = st.sidebar.selectbox(
    "Order Period",
    ["All Orders", "Night Orders", "Non-Night Orders"]
)

filtered = df[df[city_col].isin(selected_cities)].copy()

if period == "Night Orders":
    filtered = filtered[filtered["is_night"] == 1]
elif period == "Non-Night Orders":
    filtered = filtered[filtered["is_night"] == 0]

# KPI metrics
total_orders = len(filtered)
total_revenue = filtered["net_revenue"].sum()
total_gmv = filtered["gmv"].sum()
avg_delivery = filtered["delivered_minutes"].mean()

st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Orders", f"{total_orders:,.0f}")
c2.metric("Net Revenue", f"₹{total_revenue:,.0f}")
c3.metric("Total GMV", f"₹{total_gmv:,.0f}")
c4.metric("Avg Delivery Time", f"{avg_delivery:.2f} min" if pd.notna(avg_delivery) else "N/A")

st.divider()

# City performance
st.subheader("City-wise Business Performance")

city_data = filtered.groupby(city_col, as_index=False).agg(
    Total_Orders=("order_id", "count"),
    Revenue=("net_revenue", "sum")
)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        city_data,
        x=city_col,
        y="Revenue",
        title="Revenue by City",
        text_auto=".2s"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        city_data,
        x=city_col,
        y="Total_Orders",
        title="Orders by City",
        text_auto=True
    )
    st.plotly_chart(fig, use_container_width=True)

st.divider()

# Night demand analysis
st.subheader("Night Demand Analysis")

night = filtered[filtered["is_night"] == 1]

if not night.empty:
    hourly = night.groupby("order_hour", as_index=False).agg(
        Orders=("order_id", "count"),
        Revenue=("net_revenue", "sum")
    )

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            hourly,
            x="order_hour",
            y="Orders",
            title="Night Orders by Hour",
            labels={"order_hour": "Hour (IST)"}
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.line(
            hourly,
            x="order_hour",
            y="Revenue",
            markers=True,
            title="Night Revenue by Hour"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.metric("Night Orders", f"{len(night):,}")
    st.metric("Night Revenue", f"₹{night['net_revenue'].sum():,.2f}")
    st.metric("Night Average Delivery", f"{night['delivered_minutes'].mean():.2f} min")
else:
    st.info("No night orders available for the selected filters.")

st.divider()

# Night versus non-night
st.subheader("Night vs Non-Night Performance")

period_data = filtered.groupby("is_night", as_index=False).agg(
    Orders=("order_id", "count"),
    Revenue=("net_revenue", "sum")
)
period_data["Period"] = period_data["is_night"].map(
    {0: "Non-Night", 1: "Night"}
)

fig = px.bar(
    period_data,
    x="Period",
    y="Revenue",
    title="Revenue: Night vs Non-Night",
    text_auto=".2s"
)
st.plotly_chart(fig, use_container_width=True)

# Detailed data
with st.expander("View Detailed City Performance Data"):
    st.dataframe(city_data, use_container_width=True)

st.caption("Zippto Night Owl | Data Analytics Project | 2026")
