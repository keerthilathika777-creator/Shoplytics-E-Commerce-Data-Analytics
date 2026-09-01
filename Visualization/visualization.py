import pandas as pd
import matplotlib.pyplot as plt
import os

# ==========================================================
# LOAD DATA
# ==========================================================

master_path = "Data set/processed/master_orders.csv"

products_path = "Data set/processed/clean_products.csv"

reviews_path = "Data set/processed/clean_reviews.csv"

order_items_path = "Data set/processed/clean_order_items.csv"

customers_path = "Data set/processed/clean_customers.csv"

master_orders = pd.read_csv(master_path)

products = pd.read_csv(products_path)

clean_reviews = pd.read_csv(reviews_path)

order_items = pd.read_csv(order_items_path)

customers = pd.read_csv(customers_path)

print("=" * 60)
print("VISUALIZATION DATA LOADED")
print("=" * 60)

print("Master Orders:", master_orders.shape)
print("Products:", products.shape)
print("Reviews:", clean_reviews.shape)
print("Order Items:", order_items.shape)
print("Customers:", customers.shape)

# ==========================================================
# CREATE OUTPUT FOLDER
# ==========================================================

output_folder = "Data set/visualizations"

os.makedirs(output_folder, exist_ok=True)

print("\nVisualization folder ready.")


# ==========================================================
# 1. MONTHLY REVENUE TREND
# ==========================================================

monthly_revenue = (
    master_orders
    .groupby(["purchase_year", "purchase_month"])
    .agg(
        revenue=("total_payment_value", "sum")
    )
    .reset_index()
)

monthly_revenue["period"] = (
    monthly_revenue["purchase_year"].astype(str)
    + "-"
    + monthly_revenue["purchase_month"].astype(str).str.zfill(2)
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_revenue["period"],
    monthly_revenue["revenue"],
    marker="o"
)

plt.title("Monthly Revenue Trend")

plt.xlabel("Year-Month")

plt.ylabel("Revenue")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    f"{output_folder}/01_monthly_revenue_trend.png",
    dpi=300
)

plt.show()


# ==========================================================
# 2. MONTHLY ORDER TREND
# ==========================================================

monthly_orders = (
    master_orders
    .groupby(["purchase_year", "purchase_month"])
    .agg(
        orders=("order_id", "count")
    )
    .reset_index()
)

monthly_orders["period"] = (
    monthly_orders["purchase_year"].astype(str)
    + "-"
    + monthly_orders["purchase_month"].astype(str).str.zfill(2)
)

plt.figure(figsize=(12, 6))

plt.plot(
    monthly_orders["period"],
    monthly_orders["orders"],
    marker="o"
)

plt.title("Monthly Order Trend")

plt.xlabel("Year-Month")

plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    f"{output_folder}/02_monthly_order_trend.png",
    dpi=300
)

plt.show()


# ==========================================================
# 3. ORDER STATUS DISTRIBUTION
# ==========================================================

status_counts = (
    master_orders["order_status"]
    .value_counts()
)

plt.figure(figsize=(10, 6))

status_counts.plot(kind="bar")

plt.title("Order Status Distribution")

plt.xlabel("Order Status")

plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    f"{output_folder}/03_order_status_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 4. REVIEW SCORE DISTRIBUTION
# ==========================================================

review_scores = (
    clean_reviews["review_score"]
    .value_counts()
    .sort_index()
)

plt.figure(figsize=(8, 5))

review_scores.plot(kind="bar")

plt.title("Review Score Distribution")

plt.xlabel("Review Score")

plt.ylabel("Number of Reviews")

plt.xticks(rotation=0)

plt.tight_layout()

plt.savefig(
    f"{output_folder}/04_review_score_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 5. CUSTOMER SATISFACTION DISTRIBUTION
# ==========================================================

satisfaction_counts = (
    clean_reviews["satisfaction_category"]
    .value_counts()
)

plt.figure(figsize=(8, 6))

satisfaction_counts.plot(
    kind="pie",
    autopct="%1.1f%%"
)

plt.title("Customer Satisfaction Distribution")

plt.ylabel("")

plt.tight_layout()

plt.savefig(
    f"{output_folder}/05_customer_satisfaction.png",
    dpi=300
)

plt.show()


# ==========================================================
# 6. PAYMENT TYPE DISTRIBUTION
# ==========================================================

payment_counts = (
    master_orders["primary_payment_type"]
    .value_counts()
)

plt.figure(figsize=(9, 6))

payment_counts.plot(kind="bar")

plt.title("Primary Payment Type Distribution")

plt.xlabel("Payment Type")

plt.ylabel("Number of Orders")

plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    f"{output_folder}/06_payment_type_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 7. TOP PRODUCT CATEGORIES BY REVENUE
# ==========================================================

if "product_category_name_english" in products.columns:

    product_category_revenue = (
        order_items
        .merge(
            products[
                [
                    "product_id",
                    "product_category_name_english"
                ]
            ],
            on="product_id",
            how="left"
        )
        .groupby("product_category_name_english")
        .agg(
            revenue=("price", "sum")
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
        .head(15)
    )

    plt.figure(figsize=(12, 7))

    plt.barh(
        product_category_revenue[
            "product_category_name_english"
        ][::-1],
        product_category_revenue["revenue"][::-1]
    )

    plt.title("Top 15 Product Categories by Revenue")

    plt.xlabel("Revenue")

    plt.ylabel("Product Category")

    plt.tight_layout()

    plt.savefig(
        f"{output_folder}/07_top_categories_revenue.png",
        dpi=300
    )

    plt.show()


# ==========================================================
# 8. TOP PRODUCT CATEGORIES BY ITEMS SOLD
# ==========================================================

if "product_category_name_english" in products.columns:

    product_category_items = (
        order_items
        .merge(
            products[
                [
                    "product_id",
                    "product_category_name_english"
                ]
            ],
            on="product_id",
            how="left"
        )
        .groupby("product_category_name_english")
        .agg(
            items_sold=("order_item_id", "count")
        )
        .reset_index()
        .sort_values("items_sold", ascending=False)
        .head(15)
    )

    plt.figure(figsize=(12, 7))

    plt.barh(
        product_category_items[
            "product_category_name_english"
        ][::-1],
        product_category_items["items_sold"][::-1]
    )

    plt.title("Top 15 Product Categories by Items Sold")

    plt.xlabel("Items Sold")

    plt.ylabel("Product Category")

    plt.tight_layout()

    plt.savefig(
        f"{output_folder}/08_top_categories_items.png",
        dpi=300
    )

    plt.show()


# ==========================================================
# 9. DELIVERY TIME DISTRIBUTION
# ==========================================================

delivery_data = (
    master_orders[
        master_orders["delivery_days"].notna()
    ]["delivery_days"]
)

plt.figure(figsize=(10, 6))

plt.hist(
    delivery_data,
    bins=30
)

plt.title("Delivery Time Distribution")

plt.xlabel("Delivery Days")

plt.ylabel("Number of Orders")

plt.tight_layout()

plt.savefig(
    f"{output_folder}/09_delivery_time_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 10. DELIVERY DELAY DISTRIBUTION
# ==========================================================

delay_data = (
    master_orders[
        master_orders["delivery_delay_days"].notna()
    ]["delivery_delay_days"]
)

plt.figure(figsize=(10, 6))

plt.hist(
    delay_data,
    bins=40
)

plt.title("Delivery Delay Distribution")

plt.xlabel("Delivery Delay Days")

plt.ylabel("Number of Orders")

plt.tight_layout()

plt.savefig(
    f"{output_folder}/10_delivery_delay_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 11. CUSTOMER STATE DISTRIBUTION
# ==========================================================

if "customer_state" in customers.columns:

    state_counts = (
        customers["customer_state"]
        .value_counts()
        .head(15)
    )

    plt.figure(figsize=(10, 7))

    state_counts.sort_values().plot(kind="barh")

    plt.title("Top 15 Customer States")

    plt.xlabel("Number of Customers")

    plt.ylabel("State")

    plt.tight_layout()

    plt.savefig(
        f"{output_folder}/11_top_customer_states.png",
        dpi=300
    )

    plt.show()


# ==========================================================
# 12. FREIGHT VALUE DISTRIBUTION
# ==========================================================

plt.figure(figsize=(10, 6))

plt.hist(
    order_items["freight_value"],
    bins=40
)

plt.title("Freight Value Distribution")

plt.xlabel("Freight Value")

plt.ylabel("Number of Items")

plt.tight_layout()

plt.savefig(
    f"{output_folder}/12_freight_value_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 13. ORDER VALUE DISTRIBUTION
# ==========================================================

plt.figure(figsize=(10, 6))

plt.hist(
    master_orders["total_payment_value"],
    bins=40
)

plt.title("Order Value Distribution")

plt.xlabel("Order Payment Value")

plt.ylabel("Number of Orders")

plt.tight_layout()

plt.savefig(
    f"{output_folder}/13_order_value_distribution.png",
    dpi=300
)

plt.show()


# ==========================================================
# 14. REVIEW SCORE VS DELIVERY DELAY
# ==========================================================

review_order_data = master_orders[
    [
        "average_review_score",
        "delivery_delay_days"
    ]
].dropna()

plt.figure(figsize=(10, 6))

plt.scatter(
    review_order_data["delivery_delay_days"],
    review_order_data["average_review_score"],
    alpha=0.3
)

plt.title("Review Score vs Delivery Delay")

plt.xlabel("Delivery Delay Days")

plt.ylabel("Average Review Score")

plt.tight_layout()

plt.savefig(
    f"{output_folder}/14_review_vs_delivery_delay.png",
    dpi=300
)

plt.show()


# ==========================================================
# 15. FINAL VISUALIZATION SUMMARY
# ==========================================================

print("\n" + "=" * 60)
print("VISUALIZATION COMPLETED")
print("=" * 60)

print("\nCharts created:")

for file in sorted(os.listdir(output_folder)):
    if file.endswith(".png"):
        print(file)

print("\nAll charts saved to:")
print(output_folder)