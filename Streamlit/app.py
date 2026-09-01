import streamlit as st
import pandas as pd
import os
import joblib


# ============================================================
# LOAD ML MODEL
# ============================================================

model_path = "ML model/delivery_delay_model.pkl"

delivery_model = joblib.load(model_path)

# ============================================================
# E-COMMERCE ANALYTICS DASHBOARD
# ============================================================

st.set_page_config(
    page_title="E-Commerce Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ============================================================
# TITLE
# ============================================================

st.title("📊 E-Commerce Sales & Customer Analytics")
st.markdown(
    "An interactive dashboard for analyzing sales, customers, "
    "products, payments, delivery performance, and reviews."
)

st.divider()

# ============================================================
# LOAD MASTER DATA
# ============================================================

file_path = os.path.join(
    "Data set",
    "processed",
    "master_orders.csv"
)

try:
    df = pd.read_csv(file_path)

except FileNotFoundError:
    st.error(
        "master_orders.csv was not found. "
        "Please check the Data set/processed folder."
    )
    st.stop()

# ============================================================
# DATA PREPARATION
# ============================================================

if "order_purchase_timestamp" in df.columns:
    df["order_purchase_timestamp"] = pd.to_datetime(
        df["order_purchase_timestamp"],
        errors="coerce"
    )

# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("Dashboard Filters")

# Order status filter
if "order_status" in df.columns:

    statuses = sorted(
        df["order_status"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_status = st.sidebar.multiselect(
        "Order Status",
        statuses,
        default=statuses
    )

    filtered_df = df[
        df["order_status"].isin(selected_status)
    ]

else:
    filtered_df = df.copy()

# ============================================================
# KPI SECTION
# ============================================================

st.header("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

total_orders = filtered_df["order_id"].nunique()

total_revenue = filtered_df[
    "total_payment_value"
].sum()

average_order_value = filtered_df[
    "total_payment_value"
].mean()

if "average_review_score" in filtered_df.columns:
    average_rating = filtered_df[
        "average_review_score"
    ].mean()
else:
    average_rating = 0

col1.metric(
    "Total Orders",
    f"{total_orders:,}"
)

col2.metric(
    "Total Revenue",
    f"R$ {total_revenue:,.2f}"
)

col3.metric(
    "Average Order Value",
    f"R$ {average_order_value:,.2f}"
)

col4.metric(
    "Average Review Score",
    f"{average_rating:.2f} / 5"
)

st.divider()

# ============================================================
# ORDER STATUS
# ============================================================

st.header("Order Status Distribution")

status_data = (
    filtered_df["order_status"]
    .value_counts()
    .reset_index()
)

status_data.columns = [
    "Order Status",
    "Orders"
]

st.bar_chart(
    status_data.set_index("Order Status")
)

# ============================================================
# MONTHLY SALES
# ============================================================

st.header("Monthly Revenue Trend")

if "order_purchase_timestamp" in filtered_df.columns:

    monthly_sales = (
        filtered_df
        .dropna(subset=["order_purchase_timestamp"])
        .assign(
            month=lambda x:
            x["order_purchase_timestamp"].dt.to_period("M")
        )
        .groupby("month")["total_payment_value"]
        .sum()
    )

    monthly_sales.index = (
        monthly_sales.index.astype(str)
    )

    st.line_chart(monthly_sales)

# ============================================================
# PAYMENT METHODS
# ============================================================

st.header("Payment Method Analysis")

if "primary_payment_type" in filtered_df.columns:

    payment_data = (
        filtered_df["primary_payment_type"]
        .value_counts()
    )

    st.bar_chart(payment_data)

# ============================================================
# CUSTOMER SATISFACTION
# ============================================================

st.header("Customer Satisfaction")

if "order_satisfaction_category" in filtered_df.columns:

    satisfaction_data = (
        filtered_df[
            "order_satisfaction_category"
        ]
        .value_counts()
    )

    st.bar_chart(satisfaction_data)

# ============================================================
# DELIVERY PERFORMANCE
# ============================================================

st.header("Delivery Performance")

col1, col2, col3 = st.columns(3)

if "delivery_days" in filtered_df.columns:

    average_delivery = filtered_df[
        "delivery_days"
    ].mean()

    median_delivery = filtered_df[
        "delivery_days"
    ].median()

else:
    average_delivery = 0
    median_delivery = 0

if "delivery_delay_days" in filtered_df.columns:

    late_orders = (
        filtered_df["delivery_delay_days"] > 0
    ).sum()

else:
    late_orders = 0

col1.metric(
    "Average Delivery Time",
    f"{average_delivery:.2f} days"
)

col2.metric(
    "Median Delivery Time",
    f"{median_delivery:.2f} days"
)

col3.metric(
    "Late Orders",
    f"{late_orders:,}"
)

# ============================================================
# REVIEW SCORE
# ============================================================

st.header("Review Score Distribution")

if "average_review_score" in filtered_df.columns:

    review_data = (
        filtered_df[
            "average_review_score"
        ]
        .dropna()
        .round()
        .value_counts()
        .sort_index()
    )

    st.bar_chart(review_data)

# ============================================================
# TOP CUSTOMERS
# ============================================================

st.header("Top Customers by Spending")

customer_data = (
    filtered_df
    .groupby("customer_id")["total_payment_value"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.dataframe(
    customer_data.rename(
        "Total Spending"
    ).to_frame()
)

# ============================================================
# TOP ORDERS
# ============================================================

st.header("Highest Value Orders")

top_orders = (
    filtered_df[
        [
            "order_id",
            "customer_id",
            "total_payment_value"
        ]
    ]
    .sort_values(
        "total_payment_value",
        ascending=False
    )
    .head(10)
)

st.dataframe(
    top_orders,
    use_container_width=True
)

# ============================================================
# DATASET INFORMATION
# ============================================================

st.header("Dataset Information")

col1, col2 = st.columns(2)

col1.metric(
    "Rows",
    f"{len(filtered_df):,}"
)

col2.metric(
    "Columns",
    f"{len(filtered_df.columns):,}"
)

st.caption(
    "E-Commerce Sales and Customer Analytics Project"
)


# ============================================================
# DELIVERY DELAY PREDICTION
# ============================================================

st.header("Delivery Delay Prediction")

st.write(
    "Predict whether an order is likely to experience a delivery delay."
)

col1, col2 = st.columns(2)

with col1:
    total_items = st.number_input(
        "Total Items",
        min_value=1,
        value=2
    )

    total_product_price = st.number_input(
        "Total Product Price",
        min_value=0.0,
        value=100.0
    )

    total_freight_value = st.number_input(
        "Total Freight Value",
        min_value=0.0,
        value=20.0
    )

    total_payment_value = st.number_input(
        "Total Payment Value",
        min_value=0.0,
        value=120.0
    )

with col2:
    payment_count = st.number_input(
        "Payment Count",
        min_value=1,
        value=1
    )

    max_installments = st.number_input(
        "Maximum Installments",
        min_value=1,
        value=1
    )

    purchase_year = st.number_input(
        "Purchase Year",
        min_value=2016,
        max_value=2030,
        value=2018
    )

    purchase_month = st.number_input(
        "Purchase Month",
        min_value=1,
        max_value=12,
        value=1
    )


if st.button("Predict Delivery Delay"):

    prediction_data = pd.DataFrame({
        "total_items": [total_items],
        "total_product_price": [total_product_price],
        "total_freight_value": [total_freight_value],
        "total_payment_value": [total_payment_value],
        "payment_count": [payment_count],
        "max_installments": [max_installments],
        "purchase_year": [purchase_year],
        "purchase_month": [purchase_month]
    })

    prediction = delivery_model.predict(
        prediction_data
    )[0]

    probability = delivery_model.predict_proba(
        prediction_data
    )[0][1]

    if prediction == 1:

        st.error(
            f"⚠️ Delivery Delay Predicted "
            f"({probability * 100:.2f}% probability)"
        )

    else:

        st.success(
            f"✅ No Delivery Delay Predicted "
            f"({(1 - probability) * 100:.2f}% confidence)"
        )