import pandas as pd
import os

# ==========================================
# LOAD MASTER DATASET
# ==========================================

master_path = "Data set/processed/master_orders.csv"

master_orders = pd.read_csv(master_path)

clean_reviews = pd.read_csv("Data set/processed/clean_reviews.csv")

print("MASTER DATASET LOADED")
print("=" * 50)

print("Shape:")
print(master_orders.shape)

print("\nColumns:")
print(master_orders.columns.tolist())

print("\nFirst 5 Rows:")
print(master_orders.head())


# ==========================================
# 1. ORDER ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("ORDER ANALYSIS")
print("=" * 50)

# Total number of orders
total_orders = master_orders["order_id"].nunique()

print("\nTotal Orders:")
print(total_orders)

# Order status distribution
print("\nOrder Status Distribution:")
print(master_orders["order_status"].value_counts())

# Order status percentages
print("\nOrder Status Percentage:")
print(
    master_orders["order_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Orders by year
print("\nOrders By Year:")
print(master_orders["purchase_year"].value_counts().sort_index())

# Orders by month
print("\nOrders By Month:")
print(
    master_orders["purchase_month"]
    .value_counts()
    .sort_index()
)


# ==========================================
# 2. REVENUE & SALES ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("REVENUE & SALES ANALYSIS")
print("=" * 50)

# Total revenue
total_revenue = master_orders["total_payment_value"].sum()

print("\nTotal Revenue:")
print(round(total_revenue, 2))

# Average order value
average_order_value = master_orders["total_payment_value"].mean()

print("\nAverage Order Value:")
print(round(average_order_value, 2))

# Minimum order value
minimum_order_value = master_orders["total_payment_value"].min()

print("\nMinimum Order Value:")
print(round(minimum_order_value, 2))

# Maximum order value
maximum_order_value = master_orders["total_payment_value"].max()

print("\nMaximum Order Value:")
print(round(maximum_order_value, 2))

# Revenue by year
print("\nRevenue By Year:")
print(
    master_orders.groupby("purchase_year")["total_payment_value"]
    .sum()
    .round(2)
)

# Revenue by month
print("\nRevenue By Month:")
print(
    master_orders.groupby("purchase_month")["total_payment_value"]
    .sum()
    .round(2)
)



# ==========================================
# 3. PRODUCT & CATEGORY ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("PRODUCT & CATEGORY ANALYSIS")
print("=" * 50)

# Load cleaned products
products_path = "Data set/processed/clean_products.csv"

products = pd.read_csv(products_path)

print("\nProducts Dataset Shape:")
print(products.shape)

# Total unique products
print("\nTotal Unique Products:")
print(products["product_id"].nunique())

# Top 15 product categories by number of products
print("\nTop 15 Product Categories:")
print(
    products["product_category_name_english"]
    .value_counts()
    .head(15)
)

# Products sold by category
# Merge order items with products
order_items_path = "Data set/processed/clean_order_items.csv"

order_items = pd.read_csv(order_items_path)

product_sales = order_items.merge(
    products[["product_id", "product_category_name_english"]],
    on="product_id",
    how="left"
)

print("\nTop 15 Categories By Number Of Items Sold:")
print(
    product_sales["product_category_name_english"]
    .value_counts()
    .head(15)
)

# Revenue by product category
category_revenue = (
    product_sales
    .groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(15)
)

print("\nTop 15 Categories By Product Revenue:")
print(category_revenue.round(2))



# ==========================================
# 4. CUSTOMER ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("CUSTOMER ANALYSIS")
print("=" * 50)

# Load cleaned customers
customers_path = "Data set/processed/clean_customers.csv"

customers = pd.read_csv(customers_path)

# Total customers
print("\nTotal Unique Customers:")
print(customers["customer_id"].nunique())

# Number of customer states
print("\nNumber Of Customer States:")
print(customers["customer_state"].nunique())

# Top customer states
print("\nTop 10 Customer States:")
print(
    customers["customer_state"]
    .value_counts()
    .head(10)
)

# Number of customer cities
print("\nNumber Of Customer Cities:")
print(customers["customer_city"].nunique())

# Top customer cities
print("\nTop 10 Customer Cities:")
print(
    customers["customer_city"]
    .value_counts()
    .head(10)
)

# Orders per customer
orders_per_customer = (
    master_orders.groupby("customer_id")["order_id"]
    .nunique()
)

print("\nOrders Per Customer Statistics:")
print(orders_per_customer.describe())

# Repeat customers
repeat_customers = (orders_per_customer > 1).sum()

print("\nNumber Of Repeat Customers:")
print(repeat_customers)

# Repeat customer percentage
repeat_customer_percentage = (
    repeat_customers / len(orders_per_customer) * 100
)

print("\nRepeat Customer Percentage:")
print(round(repeat_customer_percentage, 2))



# ==========================================
# 5. PAYMENT ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("PAYMENT ANALYSIS")
print("=" * 50)

# Payment type distribution
print("\nPayment Type Distribution:")
print(
    master_orders["primary_payment_type"]
    .value_counts()
)

# Payment type percentage
print("\nPayment Type Percentage:")
print(
    master_orders["primary_payment_type"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Revenue by payment type
print("\nRevenue By Payment Type:")
print(
    master_orders
    .groupby("primary_payment_type")["total_payment_value"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)

# Average payment value by payment type
print("\nAverage Payment Value By Payment Type:")
print(
    master_orders
    .groupby("primary_payment_type")["total_payment_value"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)

# Payment count statistics
print("\nPayment Count Statistics:")
print(
    master_orders["payment_count"].describe()
)

# Orders with multiple payments
multiple_payment_orders = (
    master_orders["payment_count"] > 1
).sum()

print("\nOrders With Multiple Payments:")
print(multiple_payment_orders)

# Maximum installments
print("\nMaximum Installments Statistics:")
print(
    master_orders["max_installments"].describe()
)




# ==========================================
# 6. DELIVERY & LOGISTICS ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("DELIVERY & LOGISTICS ANALYSIS")
print("=" * 50)

# Delivery days statistics
print("\nDelivery Days Statistics:")
print(
    master_orders["delivery_days"].describe()
)

# Average delivery time
average_delivery_days = (
    master_orders["delivery_days"].mean()
)

print("\nAverage Delivery Days:")
print(round(average_delivery_days, 2))

# Minimum delivery time
print("\nMinimum Delivery Days:")
print(
    master_orders["delivery_days"].min()
)

# Maximum delivery time
print("\nMaximum Delivery Days:")
print(
    master_orders["delivery_days"].max()
)

# Delivery delay statistics
print("\nDelivery Delay Statistics:")
print(
    master_orders["delivery_delay_days"].describe()
)

# Average delivery delay
average_delay = (
    master_orders["delivery_delay_days"].mean()
)

print("\nAverage Delivery Delay Days:")
print(round(average_delay, 2))

# Orders delivered late
late_orders = (
    master_orders["delivery_delay_days"] > 0
).sum()

print("\nOrders Delivered Late:")
print(late_orders)

# Orders delivered on time or early
on_time_orders = (
    master_orders["delivery_delay_days"] <= 0
).sum()

print("\nOrders Delivered On Time Or Early:")
print(on_time_orders)

# Late delivery percentage
late_percentage = (
    late_orders /
    master_orders["delivery_delay_days"].notna().sum()
    * 100
)

print("\nLate Delivery Percentage:")
print(round(late_percentage, 2))

# Delivery status distribution
print("\nDelivery Status Distribution:")
print(
    master_orders["delivery_status"]
    .value_counts()
)

# Delivery status percentage
print("\nDelivery Status Percentage:")
print(
    master_orders["delivery_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Average delivery days by year
print("\nAverage Delivery Days By Year:")
print(
    master_orders
    .groupby("purchase_year")["delivery_days"]
    .mean()
    .round(2)
)

# Average delivery delay by year
print("\nAverage Delivery Delay By Year:")
print(
    master_orders
    .groupby("purchase_year")["delivery_delay_days"]
    .mean()
    .round(2)
)



# ==========================================
# 7. CUSTOMER REVIEWS & SATISFACTION ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("CUSTOMER REVIEWS & SATISFACTION ANALYSIS")
print("=" * 50)

# Average review score
print("\nAverage Review Score:")
print(
    round(master_orders["average_review_score"].mean(), 2)
)

# Review score statistics
print("\nReview Score Statistics:")
print(
    master_orders["average_review_score"].describe()
)

# Satisfaction category distribution
print("\nSatisfaction Category Distribution:")
print(
    master_orders["order_satisfaction_category"]
    .value_counts()
)

# Satisfaction percentage
print("\nSatisfaction Percentage:")
print(
    master_orders["order_satisfaction_category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Review comment distribution
print("\nReview Comment Distribution:")
print(
    master_orders["has_review_comment"]
    .value_counts()
)

# Review comment percentage
print("\nReview Comment Percentage:")
print(
    master_orders["has_review_comment"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

# Orders with reviews
orders_with_reviews = (
    master_orders["review_count"] > 0
).sum()

print("\nOrders With Reviews:")
print(orders_with_reviews)

# Orders without reviews
orders_without_reviews = (
    master_orders["review_count"] == 0
).sum()

print("\nOrders Without Reviews:")
print(orders_without_reviews)

# Average response time
print("\nAverage Review Response Time (Hours):")
print(
    round(
        master_orders["average_response_time_hours"].mean(),
        2
    )
)

# Satisfaction by order status
print("\nSatisfaction By Order Status:")
print(
    pd.crosstab(
        master_orders["order_status"],
        master_orders["order_satisfaction_category"]
    )
)

# Average review score by order status
print("\nAverage Review Score By Order Status:")
print(
    master_orders
    .groupby("order_status")["average_review_score"]
    .mean()
    .round(2)
)



# ==========================================
# 8. SELLER PERFORMANCE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("SELLER PERFORMANCE ANALYSIS")
print("=" * 50)

# Load cleaned sellers
sellers_path = "Data set/processed/clean_sellers.csv"

sellers = pd.read_csv(sellers_path)

# Total sellers
print("\nTotal Unique Sellers:")
print(sellers["seller_id"].nunique())

# Number of seller states
print("\nNumber Of Seller States:")
print(sellers["seller_state"].nunique())

# Top seller states
print("\nTop 10 Seller States:")
print(
    sellers["seller_state"]
    .value_counts()
    .head(10)
)

# Seller sales analysis
seller_sales = (
    order_items
    .groupby("seller_id")
    .agg(
        total_items_sold=("order_item_id", "count"),
        total_sales=("price", "sum"),
        total_freight=("freight_value", "sum")
    )
    .reset_index()
)

print("\nSeller Sales Summary:")
print(seller_sales.head())

# Top sellers by items sold
print("\nTop 10 Sellers By Items Sold:")
print(
    seller_sales
    .sort_values("total_items_sold", ascending=False)
    .head(10)
)

# Top sellers by revenue
print("\nTop 10 Sellers By Revenue:")
print(
    seller_sales
    .sort_values("total_sales", ascending=False)
    .head(10)
)

# Average seller revenue
print("\nAverage Seller Revenue:")
print(
    round(seller_sales["total_sales"].mean(), 2)
)

# Seller revenue statistics
print("\nSeller Revenue Statistics:")
print(
    seller_sales["total_sales"].describe()
)



# ==========================================
# 9. GEOGRAPHIC ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("GEOGRAPHIC ANALYSIS")
print("=" * 50)

# ==========================================
# CUSTOMER GEOGRAPHIC ANALYSIS
# ==========================================

# Top customer states by number of customers
print("\nTop 10 Customer States By Customers:")

top_customer_states = (
    customers
    .groupby("customer_state")["customer_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print(top_customer_states)


# Customer percentage by state
print("\nCustomer State Percentage:")

customer_state_percentage = (
    customers["customer_state"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
    .head(10)
)

print(customer_state_percentage)


# Top customer cities
print("\nTop 10 Customer Cities:")

top_customer_cities = (
    customers["customer_city"]
    .value_counts()
    .head(10)
)

print(top_customer_cities)


# ==========================================
# SELLER GEOGRAPHIC ANALYSIS
# ==========================================

print("\nTop 10 Seller States By Sellers:")

top_seller_states = (
    sellers
    .groupby("seller_state")["seller_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
)

print(top_seller_states)


print("\nTop 10 Seller Cities:")

top_seller_cities = (
    sellers["seller_city"]
    .value_counts()
    .head(10)
)

print(top_seller_cities)


# ==========================================
# CUSTOMER VS SELLER STATES
# ==========================================

print("\nCustomer Vs Seller State Distribution:")

customer_state_count = (
    customers["customer_state"]
    .value_counts()
    .rename("customers")
)

seller_state_count = (
    sellers["seller_state"]
    .value_counts()
    .rename("sellers")
)

state_comparison = pd.concat(
    [customer_state_count, seller_state_count],
    axis=1
).fillna(0)

print(
    state_comparison
    .sort_values("customers", ascending=False)
    .head(10)
)



# ==========================================
# 10. MONTHLY SALES TREND ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY SALES TREND ANALYSIS")
print("=" * 50)

# Orders by year and month
monthly_orders = (
    master_orders
    .groupby(["purchase_year", "purchase_month"])
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
)

print("\nMonthly Sales Summary:")
print(monthly_orders.head(20))


# Sort by year and month
monthly_orders = monthly_orders.sort_values(
    ["purchase_year", "purchase_month"]
)


# ==========================================
# BEST MONTH BY ORDERS
# ==========================================

best_month_orders = monthly_orders.loc[
    monthly_orders["total_orders"].idxmax()
]

print("\nBest Month By Number Of Orders:")
print(best_month_orders)


# ==========================================
# BEST MONTH BY REVENUE
# ==========================================

best_month_revenue = monthly_orders.loc[
    monthly_orders["total_revenue"].idxmax()
]

print("\nBest Month By Revenue:")
print(best_month_revenue)


# ==========================================
# WORST MONTH BY ORDERS
# ==========================================

worst_month_orders = monthly_orders.loc[
    monthly_orders["total_orders"].idxmin()
]

print("\nLowest Month By Number Of Orders:")
print(worst_month_orders)


# ==========================================
# WORST MONTH BY REVENUE
# ==========================================

worst_month_revenue = monthly_orders.loc[
    monthly_orders["total_revenue"].idxmin()
]

print("\nLowest Month By Revenue:")
print(worst_month_revenue)


# ==========================================
# YEARLY SALES SUMMARY
# ==========================================

yearly_sales = (
    master_orders
    .groupby("purchase_year")
    .agg(
        total_orders=("order_id", "nunique"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
)

print("\nYearly Sales Summary:")
print(yearly_sales)


# ==========================================
# YEAR-OVER-YEAR REVENUE GROWTH
# ==========================================

yearly_sales["revenue_growth_percentage"] = (
    yearly_sales["total_revenue"]
    .pct_change()
    .mul(100)
    .round(2)
)

print("\nYear-Over-Year Revenue Growth:")
print(yearly_sales)


# ==========================================
# 11. PRODUCT CATEGORY PERFORMANCE
# ==========================================

print("\n" + "=" * 50)
print("PRODUCT CATEGORY PERFORMANCE")
print("=" * 50)

# Category sales summary
category_performance = (
    product_sales
    .groupby("product_category_name_english")
    .agg(
        items_sold=("product_id", "count"),
        total_revenue=("price", "sum"),
        average_item_price=("price", "mean")
    )
    .reset_index()
)

# Sort by revenue
category_performance = category_performance.sort_values(
    "total_revenue",
    ascending=False
)

# Top categories by revenue
print("\nTop 15 Categories By Revenue:")
print(
    category_performance
    .head(15)
    .round(2)
)

# Top categories by items sold
print("\nTop 15 Categories By Items Sold:")
print(
    category_performance
    .sort_values("items_sold", ascending=False)
    .head(15)
)

# Highest average item price
print("\nTop 15 Categories By Average Item Price:")
print(
    category_performance
    .sort_values("average_item_price", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# CATEGORY REVENUE PERCENTAGE
# ==========================================

category_performance["revenue_percentage"] = (
    category_performance["total_revenue"]
    / category_performance["total_revenue"].sum()
    * 100
)

print("\nTop 15 Categories By Revenue Percentage:")
print(
    category_performance
    .head(15)[
        [
            "product_category_name_english",
            "total_revenue",
            "revenue_percentage"
        ]
    ]
    .round(2)
)


# ==========================================
# TOP CATEGORY
# ==========================================

top_category = category_performance.iloc[0]

print("\nTop Revenue Category:")
print(top_category)


# ==========================================
# CATEGORY SUMMARY
# ==========================================

print("\nTotal Categories:")
print(
    category_performance[
        "product_category_name_english"
    ].nunique()
)

print("\nTotal Items Sold:")
print(
    category_performance["items_sold"].sum()
)

print("\nTotal Category Revenue:")
print(
    round(category_performance["total_revenue"].sum(), 2)
)



# ==========================================
# 12. ORDER VALUE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("ORDER VALUE ANALYSIS")
print("=" * 50)

# Order value statistics
print("\nOrder Value Statistics:")
print(
    master_orders["total_payment_value"].describe()
)


# ==========================================
# ORDER VALUE CATEGORIES
# ==========================================

master_orders["order_value_category"] = pd.cut(
    master_orders["total_payment_value"],
    bins=[-1, 50, 100, 200, 500, float("inf")],
    labels=[
        "Very Low",
        "Low",
        "Medium",
        "High",
        "Very High"
    ]
)

print("\nOrder Value Category Distribution:")
print(
    master_orders["order_value_category"]
    .value_counts()
    .sort_index()
)


# ==========================================
# ORDER VALUE CATEGORY PERCENTAGE
# ==========================================

print("\nOrder Value Category Percentage:")

print(
    master_orders["order_value_category"]
    .value_counts(normalize=True)
    .sort_index()
    .mul(100)
    .round(2)
)


# ==========================================
# REVENUE BY ORDER VALUE CATEGORY
# ==========================================

print("\nRevenue By Order Value Category:")

revenue_by_value_category = (
    master_orders
    .groupby(
        "order_value_category",
        observed=True
    )["total_payment_value"]
    .sum()
    .sort_values(ascending=False)
)

print(
    revenue_by_value_category.round(2)
)


# ==========================================
# HIGH VALUE ORDERS
# ==========================================

high_value_orders = master_orders[
    master_orders["total_payment_value"] >= 500
]

print("\nNumber Of High Value Orders (>= 500):")
print(len(high_value_orders))


# ==========================================
# TOP 10 HIGHEST VALUE ORDERS
# ==========================================

print("\nTop 10 Highest Value Orders:")

print(
    master_orders[
        [
            "order_id",
            "order_status",
            "total_items",
            "total_payment_value",
            "primary_payment_type"
        ]
    ]
    .sort_values(
        "total_payment_value",
        ascending=False
    )
    .head(10)
)


# ==========================================
# AVERAGE ORDER VALUE BY STATUS
# ==========================================

print("\nAverage Order Value By Order Status:")

print(
    master_orders
    .groupby("order_status")["total_payment_value"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)


# ==========================================
# 13. FREIGHT & SHIPPING COST ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("FREIGHT & SHIPPING COST ANALYSIS")
print("=" * 50)

# ==========================================
# FREIGHT VALUE STATISTICS
# ==========================================

print("\nFreight Value Statistics:")

print(
    master_orders["total_freight_value"].describe()
)


# ==========================================
# TOTAL FREIGHT COST
# ==========================================

total_freight = (
    master_orders["total_freight_value"].sum()
)

print("\nTotal Freight Cost:")

print(round(total_freight, 2))


# ==========================================
# AVERAGE FREIGHT PER ORDER
# ==========================================

average_freight = (
    master_orders["total_freight_value"].mean()
)

print("\nAverage Freight Per Order:")

print(round(average_freight, 2))


# ==========================================
# FREIGHT AS % OF PAYMENT VALUE
# ==========================================

freight_ratio = (
    master_orders["total_freight_value"]
    / master_orders["total_payment_value"]
    * 100
)

print("\nAverage Freight As Percentage Of Payment:")

print(
    round(freight_ratio.replace([float("inf"), -float("inf")], pd.NA).mean(), 2)
)


# ==========================================
# HIGHEST FREIGHT ORDERS
# ==========================================

print("\nTop 10 Orders By Freight Cost:")

print(
    master_orders[
        [
            "order_id",
            "order_status",
            "total_items",
            "total_product_price",
            "total_freight_value",
            "total_payment_value"
        ]
    ]
    .sort_values(
        "total_freight_value",
        ascending=False
    )
    .head(10)
)


# ==========================================
# FREIGHT BY ORDER STATUS
# ==========================================

print("\nAverage Freight By Order Status:")

print(
    master_orders
    .groupby("order_status")["total_freight_value"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)


# ==========================================
# FREIGHT BY NUMBER OF ITEMS
# ==========================================

print("\nAverage Freight By Number Of Items:")

print(
    master_orders
    .groupby("total_items")["total_freight_value"]
    .mean()
    .head(15)
    .round(2)
)


# ==========================================
# 14. ORDER SIZE & ITEM ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("ORDER SIZE & ITEM ANALYSIS")
print("=" * 50)

# ==========================================
# TOTAL ITEMS SOLD
# ==========================================

total_items_sold = master_orders["total_items"].sum()

print("\nTotal Items Sold:")

print(total_items_sold)


# ==========================================
# ITEMS PER ORDER STATISTICS
# ==========================================

print("\nItems Per Order Statistics:")

print(
    master_orders["total_items"].describe()
)


# ==========================================
# AVERAGE ITEMS PER ORDER
# ==========================================

average_items = master_orders["total_items"].mean()

print("\nAverage Items Per Order:")

print(round(average_items, 2))


# ==========================================
# ORDER SIZE DISTRIBUTION
# ==========================================

print("\nOrder Size Distribution:")

order_size_distribution = (
    master_orders["total_items"]
    .value_counts()
    .sort_index()
)

print(order_size_distribution.head(15))


# ==========================================
# ORDERS WITH MULTIPLE ITEMS
# ==========================================

multiple_item_orders = (
    master_orders["total_items"] > 1
).sum()

print("\nOrders With Multiple Items:")

print(multiple_item_orders)


# ==========================================
# MULTI-ITEM ORDER PERCENTAGE
# ==========================================

multi_item_percentage = (
    multiple_item_orders
    / len(master_orders)
    * 100
)

print("\nMulti-Item Order Percentage:")

print(round(multi_item_percentage, 2))


# ==========================================
# REVENUE BY ORDER SIZE
# ==========================================

print("\nAverage Revenue By Order Size:")

average_revenue_by_size = (
    master_orders
    .groupby("total_items")["total_payment_value"]
    .mean()
    .sort_index()
    .head(15)
)

print(
    average_revenue_by_size.round(2)
)


# ==========================================
# REVENUE PER ITEM
# ==========================================

master_orders["revenue_per_item"] = (
    master_orders["total_payment_value"]
    / master_orders["total_items"]
)

print("\nRevenue Per Item Statistics:")

print(
    master_orders["revenue_per_item"].describe()
)


# ==========================================
# TOP LARGE ORDERS
# ==========================================

print("\nTop 10 Orders By Number Of Items:")

print(
    master_orders[
        [
            "order_id",
            "order_status",
            "total_items",
            "total_product_price",
            "total_freight_value",
            "total_payment_value"
        ]
    ]
    .sort_values(
        "total_items",
        ascending=False
    )
    .head(10)
)


# ==========================================
# 15. ORDER STATUS & CANCELLATION ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("ORDER STATUS & CANCELLATION ANALYSIS")
print("=" * 50)

# ==========================================
# ORDER STATUS DISTRIBUTION
# ==========================================

print("\nOrder Status Distribution:")

order_status_counts = (
    master_orders["order_status"]
    .value_counts()
)

print(order_status_counts)


# ==========================================
# ORDER STATUS PERCENTAGE
# ==========================================

print("\nOrder Status Percentage:")

order_status_percentage = (
    master_orders["order_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(order_status_percentage)


# ==========================================
# DELIVERED ORDERS
# ==========================================

delivered_orders = (
    master_orders["order_status"] == "delivered"
).sum()

print("\nDelivered Orders:")

print(delivered_orders)


# ==========================================
# CANCELED ORDERS
# ==========================================

canceled_orders = (
    master_orders["order_status"] == "canceled"
).sum()

print("\nCanceled Orders:")

print(canceled_orders)


# ==========================================
# CANCELLATION RATE
# ==========================================

cancellation_rate = (
    canceled_orders
    / len(master_orders)
    * 100
)

print("\nCancellation Rate:")

print(round(cancellation_rate, 2))


# ==========================================
# DELIVERY RATE
# ==========================================

delivery_rate = (
    delivered_orders
    / len(master_orders)
    * 100
)

print("\nDelivery Rate:")

print(round(delivery_rate, 2))


# ==========================================
# REVENUE BY ORDER STATUS
# ==========================================

print("\nTotal Payment Value By Order Status:")

revenue_by_status = (
    master_orders
    .groupby("order_status")["total_payment_value"]
    .sum()
    .sort_values(ascending=False)
)

print(
    revenue_by_status.round(2)
)


# ==========================================
# AVERAGE ORDER VALUE BY STATUS
# ==========================================

print("\nAverage Order Value By Order Status:")

average_value_by_status = (
    master_orders
    .groupby("order_status")["total_payment_value"]
    .mean()
    .sort_values(ascending=False)
)

print(
    average_value_by_status.round(2)
)


# ==========================================
# ITEMS BY ORDER STATUS
# ==========================================

print("\nAverage Items Per Order By Status:")

average_items_by_status = (
    master_orders
    .groupby("order_status")["total_items"]
    .mean()
    .sort_values(ascending=False)
)

print(
    average_items_by_status.round(2)
)



# ==========================================
# 16. DELIVERY PERFORMANCE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("DELIVERY PERFORMANCE ANALYSIS")
print("=" * 50)

# Only use orders where delivery days are available
delivery_data = master_orders[
    master_orders["delivery_days"].notna()
].copy()


# ==========================================
# DELIVERY DAYS STATISTICS
# ==========================================

print("\nDelivery Days Statistics:")

print(
    delivery_data["delivery_days"].describe()
)


# ==========================================
# AVERAGE DELIVERY TIME
# ==========================================

average_delivery_days = (
    delivery_data["delivery_days"].mean()
)

print("\nAverage Delivery Time (Days):")

print(round(average_delivery_days, 2))


# ==========================================
# MEDIAN DELIVERY TIME
# ==========================================

median_delivery_days = (
    delivery_data["delivery_days"].median()
)

print("\nMedian Delivery Time (Days):")

print(round(median_delivery_days, 2))


# ==========================================
# LATE ORDERS
# ==========================================

late_orders = delivery_data[
    delivery_data["delivery_delay_days"] > 0
]

print("\nNumber Of Late Orders:")

print(len(late_orders))


# ==========================================
# ON-TIME ORDERS
# ==========================================

on_time_orders = delivery_data[
    delivery_data["delivery_delay_days"] <= 0
]

print("\nNumber Of On-Time Orders:")

print(len(on_time_orders))


# ==========================================
# LATE ORDER RATE
# ==========================================

late_order_rate = (
    len(late_orders)
    / len(delivery_data)
    * 100
)

print("\nLate Order Rate:")

print(round(late_order_rate, 2))


# ==========================================
# ON-TIME DELIVERY RATE
# ==========================================

on_time_rate = (
    len(on_time_orders)
    / len(delivery_data)
    * 100
)

print("\nOn-Time Delivery Rate:")

print(round(on_time_rate, 2))


# ==========================================
# AVERAGE DELIVERY DELAY
# ==========================================

print("\nAverage Delivery Delay:")

print(
    round(
        delivery_data["delivery_delay_days"].mean(),
        2
    )
)


# ==========================================
# AVERAGE DELAY FOR LATE ORDERS
# ==========================================

print("\nAverage Delay Among Late Orders:")

print(
    round(
        late_orders["delivery_delay_days"].mean(),
        2
    )
)


# ==========================================
# DELIVERY STATUS DISTRIBUTION
# ==========================================

print("\nDelivery Status Distribution:")

print(
    delivery_data["delivery_status"]
    .value_counts()
)


# ==========================================
# DELIVERY STATUS PERCENTAGE
# ==========================================

print("\nDelivery Status Percentage:")

print(
    delivery_data["delivery_status"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)



# ==========================================
# 17. CUSTOMER SATISFACTION ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("CUSTOMER SATISFACTION ANALYSIS")
print("=" * 50)

# ==========================================
# REVIEW SCORE STATISTICS
# ==========================================

print("\nReview Score Statistics:")

print(
    master_orders["average_review_score"].describe()
)


# ==========================================
# AVERAGE CUSTOMER REVIEW SCORE
# ==========================================

average_review_score = (
    master_orders["average_review_score"].mean()
)

print("\nAverage Customer Review Score:")

print(round(average_review_score, 2))


# ==========================================
# SATISFACTION DISTRIBUTION
# ==========================================

print("\nCustomer Satisfaction Distribution:")

satisfaction_distribution = (
    master_orders["order_satisfaction_category"]
    .value_counts()
)

print(satisfaction_distribution)


# Customer satisfaction by category
satisfaction_summary = (
    clean_reviews
    .groupby("satisfaction_category")
    .agg(
        review_count=("review_id", "count"),
        average_score=("review_score", "mean")
    )
    .reset_index()
)

satisfaction_summary["percentage"] = (
    satisfaction_summary["review_count"]
    / satisfaction_summary["review_count"].sum()
    * 100
)

print("\nCustomer Satisfaction Summary:")
print(satisfaction_summary.round(2))


# ==========================================
# SATISFACTION PERCENTAGE
# ==========================================

print("\nCustomer Satisfaction Percentage:")

satisfaction_percentage = (
    master_orders["order_satisfaction_category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(satisfaction_percentage)


# ==========================================
# REVIEW COMMENT DISTRIBUTION
# ==========================================

print("\nReview Comment Distribution:")

print(
    master_orders["has_review_comment"]
    .value_counts()
)


# ==========================================
# ORDERS WITH COMMENTS
# ==========================================

orders_with_comments = (
    master_orders["has_review_comment"] == 1
).sum()

print("\nOrders With Review Comments:")

print(orders_with_comments)


# ==========================================
# COMMENT RATE
# ==========================================

comment_rate = (
    orders_with_comments
    / len(master_orders)
    * 100
)

print("\nReview Comment Rate:")

print(round(comment_rate, 2))


# ==========================================
# SATISFACTION BY ORDER STATUS
# ==========================================

print("\nSatisfaction By Order Status:")

satisfaction_by_status = pd.crosstab(
    master_orders["order_status"],
    master_orders["order_satisfaction_category"]
)

print(satisfaction_by_status)


# ==========================================
# AVERAGE REVIEW SCORE BY ORDER STATUS
# ==========================================

print("\nAverage Review Score By Order Status:")

print(
    master_orders
    .groupby("order_status")["average_review_score"]
    .mean()
    .sort_values(ascending=False)
    .round(2)
)



# ==========================================
# 18. PAYMENT METHOD ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("PAYMENT METHOD ANALYSIS")
print("=" * 50)

# ==========================================
# PAYMENT METHOD DISTRIBUTION
# ==========================================

print("\nPrimary Payment Type Distribution:")

payment_type_distribution = (
    master_orders["primary_payment_type"]
    .value_counts()
)

print(payment_type_distribution)


# ==========================================
# PAYMENT METHOD PERCENTAGE
# ==========================================

print("\nPrimary Payment Type Percentage:")

payment_type_percentage = (
    master_orders["primary_payment_type"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(payment_type_percentage)


# ==========================================
# REVENUE BY PAYMENT METHOD
# ==========================================

print("\nTotal Payment Value By Payment Type:")

payment_revenue = (
    master_orders
    .groupby("primary_payment_type")["total_payment_value"]
    .sum()
    .sort_values(ascending=False)
)

print(
    payment_revenue.round(2)
)


# ==========================================
# AVERAGE ORDER VALUE BY PAYMENT METHOD
# ==========================================

print("\nAverage Order Value By Payment Type:")

average_payment_value = (
    master_orders
    .groupby("primary_payment_type")["total_payment_value"]
    .mean()
    .sort_values(ascending=False)
)

print(
    average_payment_value.round(2)
)


# ==========================================
# PAYMENT COUNT BY PAYMENT METHOD
# ==========================================

print("\nAverage Number Of Payments By Payment Type:")

average_payment_count = (
    master_orders
    .groupby("primary_payment_type")["payment_count"]
    .mean()
    .sort_values(ascending=False)
)

print(
    average_payment_count.round(2)
)


# ==========================================
# INSTALLMENTS BY PAYMENT METHOD
# ==========================================

print("\nAverage Installments By Payment Type:")

average_installments = (
    master_orders
    .groupby("primary_payment_type")["max_installments"]
    .mean()
    .sort_values(ascending=False)
)

print(
    average_installments.round(2)
)



# ==========================================
# 19. SALES TREND BY MONTH
# ==========================================

print("\n" + "=" * 50)
print("SALES TREND BY MONTH")
print("=" * 50)

# ==========================================
# MONTHLY SALES SUMMARY
# ==========================================

monthly_sales = (
    master_orders
    .groupby(
        ["purchase_year", "purchase_month"]
    )
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
)

# Create a proper date for sorting
monthly_sales["year_month"] = pd.to_datetime(
    monthly_sales["purchase_year"].astype(str)
    + "-"
    + monthly_sales["purchase_month"].astype(str)
    + "-01"
)

monthly_sales = monthly_sales.sort_values("year_month")

print("\nMonthly Sales Summary:")

print(
    monthly_sales[
        [
            "year_month",
            "total_orders",
            "total_revenue",
            "average_order_value"
        ]
    ].round(2)
)


# ==========================================
# BEST MONTH BY REVENUE
# ==========================================

best_revenue_month = monthly_sales.loc[
    monthly_sales["total_revenue"].idxmax()
]

print("\nBest Month By Revenue:")

print(best_revenue_month)


# ==========================================
# BEST MONTH BY ORDER COUNT
# ==========================================

best_order_month = monthly_sales.loc[
    monthly_sales["total_orders"].idxmax()
]

print("\nBest Month By Number Of Orders:")

print(best_order_month)


# ==========================================
# LOWEST MONTH BY REVENUE
# ==========================================

lowest_revenue_month = monthly_sales.loc[
    monthly_sales["total_revenue"].idxmin()
]

print("\nLowest Month By Revenue:")

print(lowest_revenue_month)


# ==========================================
# YEARLY SALES SUMMARY
# ==========================================

print("\nYearly Sales Summary:")

yearly_sales = (
    master_orders
    .groupby("purchase_year")
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
)

print(
    yearly_sales.round(2)
)



# ==========================================
# 20. SALES BY DAY OF WEEK
# ==========================================

print("\n" + "=" * 50)
print("SALES BY DAY OF WEEK")
print("=" * 50)

# Make sure purchase timestamp is datetime
master_orders["order_purchase_timestamp"] = pd.to_datetime(
    master_orders["order_purchase_timestamp"],
    errors="coerce"
)

# Create day of week
master_orders["purchase_day_name"] = (
    master_orders["order_purchase_timestamp"]
    .dt.day_name()
)

# Day number for correct ordering
master_orders["purchase_day_number"] = (
    master_orders["order_purchase_timestamp"]
    .dt.dayofweek
)

# ==========================================
# DAILY SALES SUMMARY
# ==========================================

daily_sales = (
    master_orders
    .groupby(
        ["purchase_day_number", "purchase_day_name"]
    )
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values("purchase_day_number")
)

print("\nSales By Day Of Week:")

print(
    daily_sales[
        [
            "purchase_day_name",
            "total_orders",
            "total_revenue",
            "average_order_value"
        ]
    ].round(2)
)


# ==========================================
# BEST DAY BY ORDERS
# ==========================================

best_day_orders = daily_sales.loc[
    daily_sales["total_orders"].idxmax()
]

print("\nBest Day By Number Of Orders:")

print(best_day_orders)


# ==========================================
# BEST DAY BY REVENUE
# ==========================================

best_day_revenue = daily_sales.loc[
    daily_sales["total_revenue"].idxmax()
]

print("\nBest Day By Revenue:")

print(best_day_revenue)


# ==========================================
# AVERAGE ORDER VALUE BY DAY
# ==========================================

print("\nAverage Order Value By Day:")

print(
    daily_sales[
        ["purchase_day_name", "average_order_value"]
    ]
    .sort_values(
        "average_order_value",
        ascending=False
    )
    .round(2)
)


# ==========================================
# 21. SALES BY HOUR OF DAY
# ==========================================

print("\n" + "=" * 50)
print("SALES BY HOUR OF DAY")
print("=" * 50)

# Make sure timestamp is datetime
master_orders["order_purchase_timestamp"] = pd.to_datetime(
    master_orders["order_purchase_timestamp"],
    errors="coerce"
)

# Extract purchase hour
master_orders["purchase_hour"] = (
    master_orders["order_purchase_timestamp"].dt.hour
)

# ==========================================
# HOURLY SALES SUMMARY
# ==========================================

hourly_sales = (
    master_orders
    .groupby("purchase_hour")
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values("purchase_hour")
)

print("\nSales By Hour:")

print(
    hourly_sales.round(2)
)


# ==========================================
# BUSIEST HOUR BY ORDERS
# ==========================================

busiest_hour = hourly_sales.loc[
    hourly_sales["total_orders"].idxmax()
]

print("\nBusiest Hour By Number Of Orders:")

print(busiest_hour)


# ==========================================
# BEST HOUR BY REVENUE
# ==========================================

best_hour_revenue = hourly_sales.loc[
    hourly_sales["total_revenue"].idxmax()
]

print("\nBest Hour By Revenue:")

print(best_hour_revenue)


# ==========================================
# TOP 5 HOURS
# ==========================================

print("\nTop 5 Hours By Number Of Orders:")

print(
    hourly_sales
    .sort_values("total_orders", ascending=False)
    .head(5)
    .round(2)
)


# ==========================================
# HOURLY ORDER PERCENTAGE
# ==========================================

hourly_sales["order_percentage"] = (
    hourly_sales["total_orders"]
    / hourly_sales["total_orders"].sum()
    * 100
)

print("\nHourly Order Percentage:")

print(
    hourly_sales[
        [
            "purchase_hour",
            "total_orders",
            "order_percentage"
        ]
    ].round(2)
)



# ==========================================
# 22. SALES BY QUARTER
# ==========================================

print("\n" + "=" * 50)
print("SALES BY QUARTER")
print("=" * 50)

# ==========================================
# QUARTERLY SALES SUMMARY
# ==========================================

quarterly_sales = (
    master_orders
    .groupby("purchase_quarter")
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values("purchase_quarter")
)

print("\nQuarterly Sales Summary:")

print(
    quarterly_sales.round(2)
)


# ==========================================
# BEST QUARTER BY ORDERS
# ==========================================

best_quarter_orders = quarterly_sales.loc[
    quarterly_sales["total_orders"].idxmax()
]

print("\nBest Quarter By Number Of Orders:")

print(best_quarter_orders)


# ==========================================
# BEST QUARTER BY REVENUE
# ==========================================

best_quarter_revenue = quarterly_sales.loc[
    quarterly_sales["total_revenue"].idxmax()
]

print("\nBest Quarter By Revenue:")

print(best_quarter_revenue)


# ==========================================
# QUARTERLY REVENUE PERCENTAGE
# ==========================================

quarterly_sales["revenue_percentage"] = (
    quarterly_sales["total_revenue"]
    / quarterly_sales["total_revenue"].sum()
    * 100
)

print("\nQuarterly Revenue Percentage:")

print(
    quarterly_sales[
        [
            "purchase_quarter",
            "total_orders",
            "total_revenue",
            "revenue_percentage"
        ]
    ].round(2)
)



# ==========================================
# 23. CUSTOMER LOCATION ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("CUSTOMER LOCATION ANALYSIS")
print("=" * 50)

# ==========================================
# CUSTOMER STATE DISTRIBUTION
# ==========================================

print("\nCustomer State Distribution:")

customer_state_distribution = (
    customers["customer_state"]
    .value_counts()
)

print(
    customer_state_distribution.head(15)
)


# ==========================================
# CUSTOMER STATE PERCENTAGE
# ==========================================

print("\nCustomer State Percentage:")

customer_state_percentage = (
    customers["customer_state"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)

print(
    customer_state_percentage.head(15)
)


# ==========================================
# MERGE CUSTOMER STATE WITH ORDERS
# ==========================================

customer_location_orders = master_orders.merge(
    customers[
        ["customer_id", "customer_state", "customer_city"]
    ],
    on="customer_id",
    how="left"
)

# ==========================================
# SALES BY CUSTOMER STATE
# ==========================================

state_sales = (
    customer_location_orders
    .groupby("customer_state")
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)

print("\nSales By Customer State:")

print(
    state_sales.head(15).round(2)
)


# ==========================================
# TOP STATES BY ORDERS
# ==========================================

print("\nTop 10 States By Number Of Orders:")

print(
    state_sales
    .sort_values("total_orders", ascending=False)
    .head(10)
    .round(2)
)


# ==========================================
# TOP STATES BY REVENUE
# ==========================================

print("\nTop 10 States By Revenue:")

print(
    state_sales
    .sort_values("total_revenue", ascending=False)
    .head(10)
    .round(2)
)


# ==========================================
# CUSTOMER CITY ANALYSIS
# ==========================================

city_sales = (
    customer_location_orders
    .groupby(["customer_state", "customer_city"])
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum")
    )
    .reset_index()
    .sort_values("total_orders", ascending=False)
)

print("\nTop 15 Customer Cities By Orders:")

print(
    city_sales.head(15).round(2)
)



# ==========================================
# 24. SELLER PERFORMANCE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("SELLER PERFORMANCE ANALYSIS")
print("=" * 50)

# ==========================================
# SELLER SALES SUMMARY
# ==========================================

seller_sales = (
    order_items
    .groupby("seller_id")
    .agg(
        total_items_sold=("order_item_id", "count"),
        total_revenue=("price", "sum"),
        total_freight=("freight_value", "sum"),
        average_item_price=("price", "mean")
    )
    .reset_index()
)

# ==========================================
# TOP SELLERS BY REVENUE
# ==========================================

print("\nTop 15 Sellers By Revenue:")

print(
    seller_sales
    .sort_values("total_revenue", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# TOP SELLERS BY ITEMS SOLD
# ==========================================

print("\nTop 15 Sellers By Items Sold:")

print(
    seller_sales
    .sort_values("total_items_sold", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# TOP SELLERS BY AVERAGE PRICE
# ==========================================

print("\nTop 15 Sellers By Average Item Price:")

print(
    seller_sales
    .sort_values("average_item_price", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# SELLER FREIGHT ANALYSIS
# ==========================================

print("\nTop 15 Sellers By Freight Value:")

print(
    seller_sales
    .sort_values("total_freight", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# SELLER SUMMARY
# ==========================================

print("\nTotal Sellers:")

print(
    seller_sales["seller_id"].nunique()
)

print("\nTotal Items Sold By Sellers:")

print(
    seller_sales["total_items_sold"].sum()
)

print("\nTotal Seller Revenue:")

print(
    round(seller_sales["total_revenue"].sum(), 2)
)



# ==========================================
# 25. PRODUCT PERFORMANCE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("PRODUCT PERFORMANCE ANALYSIS")
print("=" * 50)

# ==========================================
# PRODUCT SALES SUMMARY
# ==========================================

product_performance = (
    order_items
    .groupby("product_id")
    .agg(
        items_sold=("order_item_id", "count"),
        total_revenue=("price", "sum"),
        total_freight=("freight_value", "sum"),
        average_price=("price", "mean")
    )
    .reset_index()
)

# ==========================================
# TOP PRODUCTS BY REVENUE
# ==========================================

print("\nTop 15 Products By Revenue:")

print(
    product_performance
    .sort_values("total_revenue", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# TOP PRODUCTS BY ITEMS SOLD
# ==========================================

print("\nTop 15 Products By Items Sold:")

print(
    product_performance
    .sort_values("items_sold", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# HIGHEST PRICED PRODUCTS
# ==========================================

print("\nTop 15 Products By Average Price:")

print(
    product_performance
    .sort_values("average_price", ascending=False)
    .head(15)
    .round(2)
)


# ==========================================
# PRODUCT PERFORMANCE SUMMARY
# ==========================================

print("\nTotal Unique Products Sold:")

print(
    product_performance["product_id"].nunique()
)

print("\nTotal Items Sold:")

print(
    product_performance["items_sold"].sum()
)

print("\nTotal Product Revenue:")

print(
    round(product_performance["total_revenue"].sum(), 2)
)


# ==========================================
# 26. PRODUCT CATEGORY PERFORMANCE
# ==========================================

print("\n" + "=" * 50)
print("PRODUCT CATEGORY PERFORMANCE")
print("=" * 50)

# ==========================================
# MERGE PRODUCT CATEGORY WITH ORDER ITEMS
# ==========================================

category_data = order_items.merge(
    products[
        ["product_id", "product_category_name_english"]
    ],
    on="product_id",
    how="left"
)

# ==========================================
# CATEGORY SALES SUMMARY
# ==========================================

category_performance = (
    category_data
    .groupby("product_category_name_english")
    .agg(
        items_sold=("order_item_id", "count"),
        total_revenue=("price", "sum"),
        total_freight=("freight_value", "sum"),
        average_price=("price", "mean")
    )
    .reset_index()
)

# ==========================================
# TOP CATEGORIES BY REVENUE
# ==========================================

print("\nTop 15 Categories By Revenue:")

print(
    category_performance
    .sort_values("total_revenue", ascending=False)
    .head(15)
    .round(2)
)

# ==========================================
# TOP CATEGORIES BY ITEMS SOLD
# ==========================================

print("\nTop 15 Categories By Items Sold:")

print(
    category_performance
    .sort_values("items_sold", ascending=False)
    .head(15)
    .round(2)
)

# ==========================================
# TOP CATEGORIES BY AVERAGE PRICE
# ==========================================

print("\nTop 15 Categories By Average Price:")

print(
    category_performance
    .sort_values("average_price", ascending=False)
    .head(15)
    .round(2)
)

# ==========================================
# CATEGORY REVENUE PERCENTAGE
# ==========================================

category_performance["revenue_percentage"] = (
    category_performance["total_revenue"]
    / category_performance["total_revenue"].sum()
    * 100
)

print("\nTop 15 Categories By Revenue Percentage:")

print(
    category_performance
    .sort_values("revenue_percentage", ascending=False)
    .head(15)[
        [
            "product_category_name_english",
            "total_revenue",
            "revenue_percentage"
        ]
    ].round(2)
)

# ==========================================
# CATEGORY SUMMARY
# ==========================================

print("\nTotal Product Categories:")

print(
    category_performance[
        "product_category_name_english"
    ].nunique()
)

print("\nTotal Category Revenue:")

print(
    round(
        category_performance["total_revenue"].sum(),
        2
    )
)



# ==========================================
# 27. PAYMENT METHOD ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("PAYMENT METHOD ANALYSIS")
print("=" * 50)

# ==========================================
# PAYMENT METHOD SUMMARY
# ==========================================

payment_method_analysis = (
    master_orders
    .groupby("primary_payment_type")
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_payment=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values("total_orders", ascending=False)
)

print("\nPayment Method Summary:")

print(
    payment_method_analysis.round(2)
)

# ==========================================
# PAYMENT METHOD PERCENTAGE
# ==========================================

payment_method_analysis["order_percentage"] = (
    payment_method_analysis["total_orders"]
    / payment_method_analysis["total_orders"].sum()
    * 100
)

print("\nPayment Method Order Percentage:")

print(
    payment_method_analysis[
        [
            "primary_payment_type",
            "total_orders",
            "order_percentage"
        ]
    ].round(2)
)

# ==========================================
# PAYMENT METHOD BY REVENUE
# ==========================================

print("\nPayment Methods By Revenue:")

print(
    payment_method_analysis
    .sort_values("total_revenue", ascending=False)
    .round(2)
)

# ==========================================
# MOST USED PAYMENT METHOD
# ==========================================

most_used_payment = payment_method_analysis.loc[
    payment_method_analysis["total_orders"].idxmax()
]

print("\nMost Used Payment Method:")

print(most_used_payment)

# ==========================================
# HIGHEST REVENUE PAYMENT METHOD
# ==========================================

highest_revenue_payment = payment_method_analysis.loc[
    payment_method_analysis["total_revenue"].idxmax()
]

print("\nHighest Revenue Payment Method:")

print(highest_revenue_payment)



# ==========================================
# 28. CUSTOMER SATISFACTION ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("CUSTOMER SATISFACTION ANALYSIS")
print("=" * 50)

# ==========================================
# REVIEW SCORE DISTRIBUTION
# ==========================================

satisfaction_analysis = (
    clean_reviews
    .groupby("review_score")
    .agg(
        review_count=("review_id", "count")
    )
    .reset_index()
    .sort_values("review_score")
)

satisfaction_analysis["percentage"] = (
    satisfaction_analysis["review_count"]
    / satisfaction_analysis["review_count"].sum()
    * 100
)

print("\nReview Score Distribution:")

print(
    satisfaction_analysis.round(2)
)

# ==========================================
# SATISFACTION CATEGORY
# ==========================================

category_satisfaction = (
    clean_reviews
    .groupby("satisfaction_category")
    .agg(
        review_count=("review_id", "count"),
        average_score=("review_score", "mean")
    )
    .reset_index()
)

category_satisfaction["percentage"] = (
    category_satisfaction["review_count"]
    / category_satisfaction["review_count"].sum()
    * 100
)

print("\nSatisfaction Category Analysis:")

print(
    category_satisfaction.round(2)
)

# ==========================================
# OVERALL AVERAGE SCORE
# ==========================================

overall_review_score = clean_reviews["review_score"].mean()

print("\nOverall Average Review Score:")

print(
    round(overall_review_score, 2)
)

# ==========================================
# POSITIVE REVIEW PERCENTAGE
# ==========================================

positive_reviews = (
    clean_reviews["review_score"] >= 4
).sum()

positive_percentage = (
    positive_reviews
    / len(clean_reviews)
    * 100
)

print("\nPositive Reviews (4 or 5):")

print(positive_reviews)

print("\nPositive Review Percentage:")

print(
    round(positive_percentage, 2)
)

# ==========================================
# NEGATIVE REVIEW PERCENTAGE
# ==========================================

negative_reviews = (
    clean_reviews["review_score"] <= 2
).sum()

negative_percentage = (
    negative_reviews
    / len(clean_reviews)
    * 100
)

print("\nNegative Reviews (1 or 2):")

print(negative_reviews)

print("\nNegative Review Percentage:")

print(
    round(negative_percentage, 2)
)



# ==========================================
# 29. DELIVERY PERFORMANCE ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("DELIVERY PERFORMANCE ANALYSIS")
print("=" * 50)

# ==========================================
# DELIVERED ORDERS ONLY
# ==========================================

delivered_orders = master_orders[
    master_orders["order_status"] == "delivered"
].copy()

# ==========================================
# DELIVERY DAYS STATISTICS
# ==========================================

delivery_statistics = delivered_orders[
    "delivery_days"
].describe()

print("\nDelivery Days Statistics:")

print(
    delivery_statistics.round(2)
)

# ==========================================
# AVERAGE DELIVERY TIME
# ==========================================

average_delivery_days = delivered_orders[
    "delivery_days"
].mean()

print("\nAverage Delivery Time (Days):")

print(
    round(average_delivery_days, 2)
)

# ==========================================
# ON-TIME VS LATE ORDERS
# ==========================================

on_time_orders = (
    delivered_orders["delivery_delay_days"] <= 0
).sum()

late_orders = (
    delivered_orders["delivery_delay_days"] > 0
).sum()

print("\nOn-Time Orders:")

print(on_time_orders)

print("\nLate Orders:")

print(late_orders)

# ==========================================
# ON-TIME DELIVERY PERCENTAGE
# ==========================================

on_time_percentage = (
    on_time_orders
    / len(delivered_orders)
    * 100
)

late_percentage = (
    late_orders
    / len(delivered_orders)
    * 100
)

print("\nOn-Time Delivery Percentage:")

print(
    round(on_time_percentage, 2)
)

print("\nLate Delivery Percentage:")

print(
    round(late_percentage, 2)
)

# ==========================================
# AVERAGE DELIVERY DELAY
# ==========================================

average_delay = delivered_orders[
    "delivery_delay_days"
].mean()

print("\nAverage Delivery Delay (Days):")

print(
    round(average_delay, 2)
)

# ==========================================
# DELIVERY STATUS DISTRIBUTION
# ==========================================

print("\nDelivery Status Distribution:")

print(
    delivered_orders["delivery_status"]
    .value_counts()
)



# ==========================================
# 30. MONTHLY SALES TREND
# ==========================================

print("\n" + "=" * 50)
print("MONTHLY SALES TREND")
print("=" * 50)

# ==========================================
# MONTHLY SALES SUMMARY
# ==========================================

monthly_sales = (
    master_orders
    .groupby(["purchase_year", "purchase_month"])
    .agg(
        total_orders=("order_id", "count"),
        total_revenue=("total_payment_value", "sum"),
        average_order_value=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values(["purchase_year", "purchase_month"])
)

print("\nMonthly Sales Summary:")

print(
    monthly_sales.round(2)
)

# ==========================================
# BEST MONTH BY ORDERS
# ==========================================

best_month_orders = monthly_sales.loc[
    monthly_sales["total_orders"].idxmax()
]

print("\nBest Month By Number Of Orders:")

print(best_month_orders)

# ==========================================
# BEST MONTH BY REVENUE
# ==========================================

best_month_revenue = monthly_sales.loc[
    monthly_sales["total_revenue"].idxmax()
]

print("\nBest Month By Revenue:")

print(best_month_revenue)

# ==========================================
# MONTHLY REVENUE PERCENTAGE
# ==========================================

monthly_sales["revenue_percentage"] = (
    monthly_sales["total_revenue"]
    / monthly_sales["total_revenue"].sum()
    * 100
)

print("\nMonthly Revenue Percentage:")

print(
    monthly_sales[
        [
            "purchase_year",
            "purchase_month",
            "total_orders",
            "total_revenue",
            "revenue_percentage"
        ]
    ].round(2)
)



# ==========================================
# DELIVERY PERFORMANCE ANALYSIS
# ==========================================

delivered_orders = master_orders[
    master_orders["order_status"] == "delivered"
].copy()

print("\nTotal Delivered Orders:")
print(len(delivered_orders))

# Average delivery time
average_delivery_days = delivered_orders["delivery_days"].mean()

print("\nAverage Delivery Time (Days):")
print(round(average_delivery_days, 2))

# Median delivery time
median_delivery_days = delivered_orders["delivery_days"].median()

print("\nMedian Delivery Time (Days):")
print(round(median_delivery_days, 2))

# Late orders
late_orders = (
    delivered_orders["delivery_delay_days"] > 0
).sum()

on_time_orders = (
    delivered_orders["delivery_delay_days"] <= 0
).sum()

print("\nLate Orders:")
print(late_orders)

print("\nOn-Time / Early Orders:")
print(on_time_orders)

# Percentages
late_percentage = (
    late_orders / len(delivered_orders)
) * 100

on_time_percentage = (
    on_time_orders / len(delivered_orders)
) * 100

print("\nLate Delivery Percentage:")
print(round(late_percentage, 2))

print("\nOn-Time / Early Delivery Percentage:")
print(round(on_time_percentage, 2))



# ==========================================
# PAYMENT ANALYSIS
# ==========================================

print("\n" + "=" * 50)
print("PAYMENT ANALYSIS")
print("=" * 50)

# Payment type distribution
payment_type_summary = (
    master_orders
    .groupby("primary_payment_type")
    .agg(
        order_count=("order_id", "count"),
        total_payment=("total_payment_value", "sum"),
        average_payment=("total_payment_value", "mean")
    )
    .reset_index()
    .sort_values("order_count", ascending=False)
)

payment_type_summary["percentage"] = (
    payment_type_summary["order_count"]
    / payment_type_summary["order_count"].sum()
    * 100
)

print("\nPayment Type Summary:")
print(payment_type_summary.round(2))

# Overall payment statistics
print("\nTotal Payment Value:")
print(round(master_orders["total_payment_value"].sum(), 2))

print("\nAverage Order Payment:")
print(round(master_orders["total_payment_value"].mean(), 2))

print("\nMedian Order Payment:")
print(round(master_orders["total_payment_value"].median(), 2))

# Multiple payment orders
multiple_payment_orders = (
    master_orders["payment_count"] > 1
).sum()

print("\nOrders With Multiple Payments:")
print(multiple_payment_orders)

multiple_payment_percentage = (
    multiple_payment_orders
    / len(master_orders)
    * 100
)

print("\nMultiple Payment Order Percentage:")
print(round(multiple_payment_percentage, 2))



# ==========================================================
# 33. ORDER STATUS ANALYSIS
# ==========================================================

print("\n" + "=" * 50)
print("ORDER STATUS ANALYSIS")
print("=" * 50)

status_analysis = (
    master_orders
    .groupby("order_status")
    .agg(
        order_count=("order_id", "count"),
        total_revenue=("total_payment_value", "sum")
    )
    .reset_index()
)

status_analysis["percentage"] = (
    status_analysis["order_count"]
    / status_analysis["order_count"].sum()
    * 100
)

print("\nOrder Status Summary:")

print(
    status_analysis
    .sort_values("order_count", ascending=False)
    .round(2)
)


# ==========================================================
# 34. SHIPPING / FREIGHT ANALYSIS
# ==========================================================

print("\n" + "=" * 50)
print("SHIPPING / FREIGHT ANALYSIS")
print("=" * 50)

freight_statistics = order_items["freight_value"].describe()

print("\nFreight Value Statistics:")

print(
    freight_statistics.round(2)
)

total_freight = order_items["freight_value"].sum()

average_freight = order_items["freight_value"].mean()

print("\nTotal Freight Value:")
print(round(total_freight, 2))

print("\nAverage Freight Per Item:")
print(round(average_freight, 2))



# ==========================================================
# 35. CUSTOMER LOCATION ANALYSIS
# ==========================================================

print("\n" + "=" * 50)
print("CUSTOMER LOCATION ANALYSIS")
print("=" * 50)

customer_state_analysis = (
    customers
    .groupby("customer_state")
    .agg(
        customer_count=("customer_id", "count")
    )
    .reset_index()
    .sort_values("customer_count", ascending=False)
)

customer_state_analysis["percentage"] = (
    customer_state_analysis["customer_count"]
    / customer_state_analysis["customer_count"].sum()
    * 100
)

print("\nTop 15 Customer States:")

print(
    customer_state_analysis
    .head(15)
    .round(2)
)


# ==========================================================
# 36. REVIEW COMMENT ANALYSIS
# ==========================================================

print("\n" + "=" * 50)
print("REVIEW COMMENT ANALYSIS")
print("=" * 50)

comment_analysis = (
    clean_reviews
    .groupby("has_comment")
    .agg(
        review_count=("review_id", "count"),
        average_score=("review_score", "mean")
    )
    .reset_index()
)

comment_analysis["percentage"] = (
    comment_analysis["review_count"]
    / comment_analysis["review_count"].sum()
    * 100
)

print("\nReview Comment Summary:")

print(
    comment_analysis.round(2)
)



# ==========================================================
# 37. FINAL BUSINESS KPI SUMMARY
# ==========================================================

print("\n" + "=" * 50)
print("FINAL BUSINESS KPI SUMMARY")
print("=" * 50)

total_orders = master_orders["order_id"].nunique()

total_customers = customers["customer_id"].nunique()

total_products = products["product_id"].nunique()

total_sellers = sellers["seller_id"].nunique()

total_revenue = master_orders["total_payment_value"].sum()

average_order_value = (
    master_orders["total_payment_value"].mean()
)

average_review_score = (
    clean_reviews["review_score"].mean()
)

delivered_orders_count = (
    master_orders["order_status"] == "delivered"
).sum()

delivery_rate = (
    delivered_orders_count
    / total_orders
    * 100
)

print("\nTotal Orders:")
print(total_orders)

print("\nTotal Customers:")
print(total_customers)

print("\nTotal Products:")
print(total_products)

print("\nTotal Sellers:")
print(total_sellers)

print("\nTotal Revenue:")
print(round(total_revenue, 2))

print("\nAverage Order Value:")
print(round(average_order_value, 2))

print("\nAverage Review Score:")
print(round(average_review_score, 2))

print("\nDelivered Orders:")
print(delivered_orders_count)

print("\nDelivery Rate:")
print(round(delivery_rate, 2), "%")


# ==========================================================
# FINAL MESSAGE
# ==========================================================

print("\n" + "=" * 50)
print("DATA INTERPRETATION COMPLETED")
print("=" * 50)

print("\nAll major business analyses have been completed successfully.")