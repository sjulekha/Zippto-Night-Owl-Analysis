
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Owl Dashboard",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Owl – Business Performance Dashboard")
st.caption("Business performance | Night demand | Profitability | A/B testing")

st.sidebar.header("Dashboard Filters")
city = st.sidebar.selectbox(
    "Select City",
    ["All Cities", "Bengaluru", "Mumbai", "Gurugram", "Hyderabad"]
)

# City-level night analysis
city_data = pd.DataFrame({
    "City": ["Bengaluru", "Mumbai", "Gurugram", "Hyderabad"],
    "Orders": [107135, 97030, 56772, 56044],
    "Revenue": [14648520.95, 13264701.73, 7785310.40, 7659036.72],
    "Night Orders": [10070, 8973, 5239, 5061],
    "Night Revenue": [1151935.17, 1014024.25, 590355.51, 580269.48],
    "Night Contribution": [-17814.83, -84420.75, -265379.49, -263895.52]
})

if city != "All Cities":
    city_data = city_data[city_data["City"] == city]

st.subheader("1. Overall Business Performance")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Orders", "316,981")
c2.metric("Total GMV", "₹17.96 Cr")
c3.metric("Net Revenue", "₹4.34 Cr")
c4.metric("Avg Delivery Time", "9.44 min")

st.divider()

st.subheader("2. City-wise Performance")

left, right = st.columns(2)

with left:
    st.markdown("**Total Revenue by City**")
    st.bar_chart(city_data.set_index("City")["Revenue"])

with right:
    st.markdown("**Total Orders by City**")
    st.bar_chart(city_data.set_index("City")["Orders"])

st.dataframe(city_data[["City", "Orders", "Revenue"]], use_container_width=True)

st.divider()

st.subheader("3. Night Owl Performance")

c1, c2, c3 = st.columns(3)
c1.metric("Night Orders", "29,343")
c2.metric("Night Revenue", "₹33.37 Lakh")
c3.metric("Night Avg Delivery", "12.51 min")

st.markdown("**Night demand by hour (00:00–04:00 IST)**")

hourly = pd.DataFrame({
    "Hour": ["12 AM", "1 AM", "2 AM", "3 AM"],
    "Orders": [12281, 8796, 5303, 2963],
    "Revenue": [1398223.77, 995672.93, 604185.41, 338500.62]
})

left, right = st.columns(2)
with left:
    st.bar_chart(hourly.set_index("Hour")["Orders"])
with right:
    st.bar_chart(hourly.set_index("Hour")["Revenue"])

st.markdown("**Night vs Non-Night delivery time**")
st.dataframe(pd.DataFrame({
    "Period": ["Night", "Non-Night"],
    "Orders": [29343, 287638],
    "Average Delivery (min)": [12.51, 9.12],
    "Revenue": [3336584.41, 40020985.39]
}), use_container_width=True)

st.divider()

st.subheader("4. Night Profitability")

st.metric("Total Night Operating Cost", "₹39.68 Lakh")
st.metric("Night Contribution", "−₹6.32 Lakh")
st.metric("Contribution Margin", "−18.93%")
st.metric("Break-even Orders", "42,308")

st.markdown("**City-wise Night Contribution**")
st.bar_chart(city_data.set_index("City")["Night Contribution"])

st.dataframe(
    city_data[["City", "Night Orders", "Night Revenue", "Night Contribution"]],
    use_container_width=True
)

st.info(
    "The night operation is currently loss-making. "
    "Bengaluru is closest to break-even, while Gurugram and Hyderabad "
    "show the largest contribution losses."
)

st.divider()

st.subheader("5. Free Delivery A/B Test")

ab = pd.DataFrame({
    "Experiment Group": ["Control", "Free Delivery"],
    "Customers": [20902, 21098],
    "Orders": [85101, 88625],
    "Average Orders per Customer": [4.07, 4.20],
    "Revenue per Customer": [557.14, 557.32]
})

st.dataframe(ab, use_container_width=True)

c1, c2, c3 = st.columns(3)
c1.metric("Incremental Orders", "2,726")
c2.metric("Orders Uplift", "+3.17%")
c3.metric("Revenue Difference / Customer", "₹0.18")

st.markdown("""
**Experiment conclusion**

- Order uplift was statistically significant (p = 0.000115).
- Revenue per customer difference was not significant (p = 0.969125).
- Conversion difference was not significant (p = 0.89089).

Free delivery increased order frequency, but the experiment did not
establish a statistically significant revenue improvement.
""")

st.divider()

st.subheader("6. Business Recommendations")

st.markdown("""
1. Improve night-time unit economics before expanding the service.
2. Prioritise Bengaluru, which is closest to night break-even.
3. Review store and rider costs in Gurugram and Hyderabad.
4. Evaluate free delivery based on profitability, not order growth alone.
5. Monitor delivery performance during night hours.
""")

st.caption(
    "Zippto Night Owl | Business Analytics Project | "
    "Analysis based on the completed project dataset"
)
