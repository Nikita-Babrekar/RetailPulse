
import streamlit as st
import pandas as pd
import plotly.express as px

from utils.cleaning import load_dataset, clean_dataset
from utils.database import create_database
from utils.analysis import (
    get_sales_kpis,
    get_monthly_sales,
    get_category_performance,
    get_region_performance,
    get_top_products,
    get_customer_metrics,
    get_top_customers,
    get_loss_making_products
)

st.set_page_config(
    page_title="RetailPulse Analytics",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #F5F7FB;
}
[data-testid="stMetric"] {
    background-color: grey;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E5E7EB;
}
</style>
""", unsafe_allow_html=True)


@st.cache_data
def prepare_database():
    raw = load_dataset("data/superstore.csv")
    cleaned, report = clean_dataset(raw)
    create_database(cleaned)
    return report


try:
    report = prepare_database()
except Exception as e:
    st.error(f"Data preparation failed: {e}")
    st.stop()


st.sidebar.title("RetailPulse")
st.sidebar.caption("Business Intelligence Dashboard")

page = st.sidebar.radio(
    "Navigation",
    [
        "Sales Overview",
        "Product Analysis",
        "Customer Analysis",
        "Regional Analysis",
        "Data Quality"
    ]
)


# SALES OVERVIEW

if page == "Sales Overview":

    st.title("Sales Performance Overview")
    st.caption("Understand overall business performance")

    kpi = get_sales_kpis().iloc[0]

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Revenue", f"${kpi['Total_Revenue']:,.2f}")
    c2.metric("Total Profit", f"${kpi['Total_Profit']:,.2f}")
    c3.metric("Total Orders", f"{int(kpi['Total_Orders']):,}")
    c4.metric("Profit Margin", f"{kpi['Profit_Margin']:.2f}%")

    st.divider()

    monthly = get_monthly_sales()

    col1, col2 = st.columns(2)

    with col1:
        fig = px.line(
            monthly,
            x="Month",
            y="Revenue",
            markers=True,
            title="Monthly Revenue Trend"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            monthly,
            x="Month",
            y="Profit",
            title="Monthly Profit Trend"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Category Performance")

    category = get_category_performance()

    fig = px.bar(
        category,
        x="Category",
        y="Revenue",
        color="Category",
        title="Revenue by Category"
    )

    st.plotly_chart(fig, use_container_width=True)


# PRODUCT ANALYSIS

elif page == "Product Analysis":

    st.title("Product Performance Analysis")

    products = get_top_products()

    fig = px.bar(
        products,
        x="Revenue",
        y="Product",
        orientation="h",
        title="Top 10 Products by Revenue"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Product Performance Table")
    st.dataframe(products, use_container_width=True)

    st.subheader("Loss-Making Products")

    losses = get_loss_making_products()

    st.dataframe(losses, use_container_width=True)


# CUSTOMER ANALYSIS

elif page == "Customer Analysis":

    st.title("Customer Analytics")

    customer = get_customer_metrics().iloc[0]

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Customers", f"{int(customer['Total_Customers']):,}")
    c2.metric("Average Order Value", f"${customer['Average_Order_Value']:,.2f}")
    c3.metric("Revenue per Customer", f"${customer['Revenue_Per_Customer']:,.2f}")

    st.subheader("Top Customers")

    top_customers = get_top_customers()

    st.dataframe(top_customers, use_container_width=True)


# REGIONAL ANALYSIS

elif page == "Regional Analysis":

    st.title("Regional Business Performance")

    regions = get_region_performance()

    col1, col2 = st.columns(2)

    with col1:
        fig = px.bar(
            regions,
            x="Region",
            y="Revenue",
            color="Region",
            title="Revenue by Region"
        )
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        fig = px.bar(
            regions,
            x="Region",
            y="Profit",
            color="Region",
            title="Profit by Region"
        )
        st.plotly_chart(fig, use_container_width=True)

    st.dataframe(regions, use_container_width=True)


# DATA QUALITY

elif page == "Data Quality":

    st.title("Data Quality Report")
    st.caption("Summary of raw dataset cleaning")

    for key, value in report.items():
        st.metric(key, value)

    st.success("Data preparation completed.")

    st.subheader("Cleaning Summary")
    st.write(
        "The raw dataset was processed to remove duplicates, "
        "handle missing values, convert data types and identify "
        "invalid records."
    )

