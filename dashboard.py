import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"


def get_json(endpoint: str):
    """Small helper to fetch JSON from the API."""
    try:
        response = requests.get(f"{API_URL}{endpoint}", timeout=5)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as error:
        st.error(f"API request failed for {endpoint}: {error}")
        st.stop()


st.set_page_config(
    page_title="Smart Business Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Smart Business Analytics Dashboard")
st.caption("PostgreSQL + FastAPI + Streamlit analytics project")

# =======================
# Data loading
# =======================
revenue_data = get_json("/revenue")
customers_data = get_json("/top-customers")
products_data = get_json("/top-products?limit=5")
category_data = get_json("/revenue-by-category")
employee_data = get_json("/employee-performance")

customers_df = pd.DataFrame(customers_data)
products_df = pd.DataFrame(products_data)
category_df = pd.DataFrame(category_data)
employee_df = pd.DataFrame(employee_data)

# =======================
# KPI Section
# =======================
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Revenue",
        f"₹{revenue_data['total_revenue'] / 10000000:.2f} Cr"
    )

with col2:
    st.metric(
        "Top Customer",
        customers_df.iloc[0]["customer_name"]
    )

with col3:
    st.metric(
        "Top Product",
        products_df.iloc[0]["product_name"]
    )

st.divider()

# =======================
# Top Customers
# =======================
st.subheader("🏆 Top Customers")

st.dataframe(
    customers_df,
    hide_index=True,
    use_container_width=True
)

st.divider()

# =======================
# Top Products
# =======================
st.subheader("📦 Top Products")

st.dataframe(
    products_df,
    hide_index=True,
    use_container_width=True
)

st.subheader("📈 Top Product Revenue Chart")

st.bar_chart(
    products_df.set_index("product_name")["revenue"]
)

st.divider()

# =======================
# Revenue By Category
# =======================
st.subheader("📊 Revenue By Category")

st.dataframe(
    category_df,
    hide_index=True,
    use_container_width=True
)

st.subheader("📊 Category Revenue Chart")

st.bar_chart(
    category_df.set_index("category")["revenue"]
)

st.divider()

# =======================
# Employee Performance
# =======================
st.subheader("👨‍💼 Employee Performance")

st.dataframe(
    employee_df,
    hide_index=True,
    use_container_width=True
)
