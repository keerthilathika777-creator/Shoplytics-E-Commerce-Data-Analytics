import pandas as pd
import numpy as np
import os


# ==========================================
# 1. SET PATHS
# ==========================================

BASE_PATH = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

PROCESSED_PATH = os.path.join(
    BASE_PATH,
    "Data set",
    "processed"
)

print("Processed Data Path:")
print(PROCESSED_PATH)



# ==========================================
# 2. LOAD CUSTOMERS
# ==========================================

customers = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_customers.csv"
    )
)

print("\nCustomers:")
print(customers.shape)


# ==========================================
# 3. LOAD ORDERS
# ==========================================

orders = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_orders.csv"
    )
)

print("\nOrders:")
print(orders.shape)


# ==========================================
# 4. LOAD ORDER ITEMS
# ==========================================

order_items = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_order_items.csv"
    )
)

print("\nOrder Items:")
print(order_items.shape)


# ==========================================
# 5. LOAD PAYMENTS
# ==========================================

payments = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_payments.csv"
    )
)

print("\nPayments:")
print(payments.shape)


# ==========================================
# 6. LOAD PRODUCTS
# ==========================================

products = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_products.csv"
    )
)

print("\nProducts:")
print(products.shape)



# ==========================================
# 7. LOAD SELLERS
# ==========================================

sellers = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_sellers.csv"
    )
)

print("\nSellers:")
print(sellers.shape)



# ==========================================
# 8. LOAD REVIEWS
# ==========================================

reviews = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_reviews.csv"
    )
)

print("\nReviews:")
print(reviews.shape)



# ==========================================
# 9. LOAD GEOLOCATION SUMMARY
# ==========================================

geolocation = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "geolocation_zip_summary.csv"
    )
)

print("\nGeolocation Summary:")
print(geolocation.shape)


# ==========================================
# 10. LOAD CATEGORY TRANSLATION
# ==========================================

category_translation = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_category_translation.csv"
    )
)

print("\nCategory Translation:")
print(category_translation.shape)


# ==========================================
# 11. DATASET SUMMARY
# ==========================================

print("\n==========================================")
print("INTEGRATION DATASET SUMMARY")
print("==========================================")

datasets = {
    "Customers": customers,
    "Orders": orders,
    "Order Items": order_items,
    "Payments": payments,
    "Products": products,
    "Sellers": sellers,
    "Reviews": reviews,
    "Geolocation": geolocation,
    "Category Translation": category_translation
}

for name, df in datasets.items():
    print(
        f"{name}: {df.shape}"
    )


    # ==========================================
# 12. PRIMARY KEY VALIDATION
# ==========================================

print("\n==========================================")
print("PRIMARY KEY VALIDATION")
print("==========================================")

print("\nDuplicate Customer IDs:")
print(
    customers["customer_id"].duplicated().sum()
)

print("\nUnique Customer IDs:")
print(
    customers["customer_id"].nunique()
)

print("\nTotal Customer Rows:")
print(
    len(customers)
)


# ==========================================
# 13. ORDER PRIMARY KEY VALIDATION
# ==========================================

print("\nDuplicate Order IDs:")
print(
    orders["order_id"].duplicated().sum()
)

print("\nUnique Order IDs:")
print(
    orders["order_id"].nunique()
)

print("\nTotal Order Rows:")
print(
    len(orders)
)

# ==========================================
# 14. PRODUCT PRIMARY KEY VALIDATION
# ==========================================

print("\nDuplicate Product IDs:")
print(
    products["product_id"].duplicated().sum()
)

print("\nUnique Product IDs:")
print(
    products["product_id"].nunique()
)

print("\nTotal Product Rows:")
print(
    len(products)
)


# ==========================================
# 15. SELLER PRIMARY KEY VALIDATION
# ==========================================

print("\nDuplicate Seller IDs:")
print(
    sellers["seller_id"].duplicated().sum()
)

print("\nUnique Seller IDs:")
print(
    sellers["seller_id"].nunique()
)

print("\nTotal Seller Rows:")
print(
    len(sellers)
)


# ==========================================
# 16. REVIEW PRIMARY KEY VALIDATION
# ==========================================

print("\nDuplicate Review IDs:")
print(
    reviews["review_id"].duplicated().sum()
)

print("\nUnique Review IDs:")
print(
    reviews["review_id"].nunique()
)

print("\nTotal Review Rows:")
print(
    len(reviews)
)


# ==========================================
# 17. ORDER ITEMS KEY VALIDATION
# ==========================================

print("\n==========================================")
print("ORDER ITEMS KEY VALIDATION")
print("==========================================")

order_item_duplicates = (
    order_items
    .duplicated(
        subset=[
            "order_id",
            "order_item_id"
        ]
    )
    .sum()
)

print("\nDuplicate Order + Item IDs:")
print(
    order_item_duplicates
)

print("\nUnique Order IDs In Order Items:")
print(
    order_items["order_id"].nunique()
)

print("\nUnique Product IDs In Order Items:")
print(
    order_items["product_id"].nunique()
)

print("\nUnique Seller IDs In Order Items:")
print(
    order_items["seller_id"].nunique()
)

# ==========================================
# 18. PAYMENT KEY VALIDATION
# ==========================================

print("\n==========================================")
print("PAYMENT KEY VALIDATION")
print("==========================================")

payment_duplicates = (
    payments
    .duplicated(
        subset=[
            "order_id",
            "payment_sequential"
        ]
    )
    .sum()
)

print("\nDuplicate Order + Payment Sequence:")
print(
    payment_duplicates
)

print("\nUnique Orders With Payments:")
print(
    payments["order_id"].nunique()
)


# ==========================================
# 19. CUSTOMER FOREIGN KEY VALIDATION
# ==========================================

missing_customer_ids = (
    ~orders["customer_id"].isin(
        customers["customer_id"]
    )
)

print("\nOrders With Missing Customer IDs:")
print(
    missing_customer_ids.sum()
)

# ==========================================
# 20. ORDER FOREIGN KEY VALIDATION
# ==========================================

missing_order_ids = (
    ~order_items["order_id"].isin(
        orders["order_id"]
    )
)

print("\nOrder Items With Missing Order IDs:")
print(
    missing_order_ids.sum()
)


# ==========================================
# 21. PAYMENT FOREIGN KEY VALIDATION
# ==========================================

missing_payment_order_ids = (
    ~payments["order_id"].isin(
        orders["order_id"]
    )
)

print("\nPayments With Missing Order IDs:")
print(
    missing_payment_order_ids.sum()
)

# ==========================================
# 22. REVIEW FOREIGN KEY VALIDATION
# ==========================================

missing_review_order_ids = (
    ~reviews["order_id"].isin(
        orders["order_id"]
    )
)

print("\nReviews With Missing Order IDs:")
print(
    missing_review_order_ids.sum()
)


# ==========================================
# 23. PRODUCT FOREIGN KEY VALIDATION
# ==========================================

missing_product_ids = (
    ~order_items["product_id"].isin(
        products["product_id"]
    )
)

print("\nOrder Items With Missing Product IDs:")
print(
    missing_product_ids.sum()
)


# ==========================================
# 24. SELLER FOREIGN KEY VALIDATION
# ==========================================

missing_seller_ids = (
    ~order_items["seller_id"].isin(
        sellers["seller_id"]
    )
)

print("\nOrder Items With Missing Seller IDs:")
print(
    missing_seller_ids.sum()
)


# ==========================================
# 25. FIND ORDERS WITHOUT PAYMENT RECORDS
# ==========================================

orders_without_payment = orders[
    ~orders["order_id"].isin(
        payments["order_id"]
    )
]

print("\n==========================================")
print("ORDERS WITHOUT PAYMENT RECORDS")
print("==========================================")

print("\nNumber of Orders Without Payment:")
print(
    len(orders_without_payment)
)

print("\nOrders Without Payment:")
print(
    orders_without_payment[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp"
        ]
    ]
)


# ==========================================
# 26. CHECK ITEMS FOR ORDERS WITHOUT PAYMENT
# ==========================================

orders_without_payment_items = order_items[
    order_items["order_id"].isin(
        orders_without_payment["order_id"]
    )
]

print("\nItems For Orders Without Payment:")
print(
    orders_without_payment_items
)

# ==========================================
# 27. CHECK REVIEWS FOR ORDERS WITHOUT PAYMENT
# ==========================================

orders_without_payment_reviews = reviews[
    reviews["order_id"].isin(
        orders_without_payment["order_id"]
    )
]

print("\nReviews For Orders Without Payment:")
print(
    orders_without_payment_reviews
)

# ==========================================
# 28. CREATE ORDER ITEM SUMMARY
# ==========================================

order_item_summary = (
    order_items
    .groupby("order_id")
    .agg(
        total_items=("order_item_id", "count"),
        total_product_price=("price", "sum"),
        total_freight_value=("freight_value", "sum"),
        unique_products=("product_id", "nunique"),
        unique_sellers=("seller_id", "nunique")
    )
    .reset_index()
)

print("\n==========================================")
print("ORDER ITEM SUMMARY")
print("==========================================")

print("\nShape:")
print(
    order_item_summary.shape
)

print("\nPreview:")
print(
    order_item_summary.head()
)

print("\nDuplicate Order IDs:")
print(
    order_item_summary["order_id"].duplicated().sum()
)


# ==========================================
# 29. FIND ORDERS WITHOUT ORDER ITEMS
# ==========================================

orders_without_items = orders[
    ~orders["order_id"].isin(
        order_item_summary["order_id"]
    )
]

print("\n==========================================")
print("ORDERS WITHOUT ORDER ITEMS")
print("==========================================")

print("\nNumber of Orders Without Items:")
print(
    len(orders_without_items)
)

print("\nOrder Status Distribution:")
print(
    orders_without_items["order_status"]
    .value_counts()
)

print("\nOrders Without Items Preview:")
print(
    orders_without_items[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp"
        ]
    ].head(20)
)


# ==========================================
# 30. PAYMENTS FOR ORDERS WITHOUT ITEMS
# ==========================================

payments_without_items = payments[
    payments["order_id"].isin(
        orders_without_items["order_id"]
    )
]

print("\n==========================================")
print("PAYMENTS FOR ORDERS WITHOUT ITEMS")
print("==========================================")

print("\nNumber of Payment Records:")
print(
    len(payments_without_items)
)

print("\nPayment Value:")
print(
    payments_without_items["payment_value"].sum()
)

print("\nPayment Type Distribution:")
print(
    payments_without_items["payment_type"]
    .value_counts()
)

# ==========================================
# 31. REVIEWS FOR ORDERS WITHOUT ITEMS
# ==========================================

reviews_without_items = reviews[
    reviews["order_id"].isin(
        orders_without_items["order_id"]
    )
]

print("\n==========================================")
print("REVIEWS FOR ORDERS WITHOUT ITEMS")
print("==========================================")

print("\nNumber of Reviews:")
print(
    len(reviews_without_items)
)

print("\nReview Score Distribution:")
print(
    reviews_without_items["review_score"]
    .value_counts()
    .sort_index()
)

# ==========================================
# 32. ORDER STATUS ANALYSIS
# ==========================================

print("\nOrder Status For Orders Without Items:")

status_summary = (
    orders_without_items[
        "order_status"
    ]
    .value_counts()
    .reset_index()
)

status_summary.columns = [
    "order_status",
    "order_count"
]

print(
    status_summary
)

# ==========================================
# 33. ORDER STATUS PERCENTAGES
# ==========================================

status_summary["percentage"] = (
    status_summary["order_count"]
    / status_summary["order_count"].sum()
    * 100
)

print("\nOrder Status Percentages:")
print(
    status_summary
)



# ==========================================
# 34. CREATE PAYMENT SUMMARY
# ==========================================

payment_summary = (
    payments
    .groupby("order_id")
    .agg(
        total_payment_value=("payment_value", "sum"),
        payment_count=("payment_sequential", "count"),
        max_installments=("payment_installments", "max"),
        payment_types=("payment_type", "nunique")
    )
    .reset_index()
)

print("\n==========================================")
print("PAYMENT SUMMARY")
print("==========================================")

print("\nShape:")
print(
    payment_summary.shape
)

print("\nPreview:")
print(
    payment_summary.head()
)

print("\nDuplicate Order IDs:")
print(
    payment_summary["order_id"].duplicated().sum()
)

# ==========================================
# 35. PAYMENT SUMMARY VALIDATION
# ==========================================

print("\nTotal Original Payment Value:")
print(
    payments["payment_value"].sum()
)

print("\nTotal Payment Value After Aggregation:")
print(
    payment_summary["total_payment_value"].sum()
)

print("\nDifference:")
print(
    payments["payment_value"].sum()
    -
    payment_summary["total_payment_value"].sum()
)


# ==========================================
# 41. PAYMENT VALUE STATISTICS
# ==========================================

print("\n==========================================")
print("PAYMENT VALUE STATISTICS")
print("==========================================")

print(
    payment_summary["total_payment_value"].describe()
)

# ==========================================
# 42. MULTIPLE PAYMENT ORDERS
# ==========================================

multiple_payment_orders = payment_summary[
    payment_summary["payment_count"] > 1
]

print("\n==========================================")
print("MULTIPLE PAYMENT ORDERS")
print("==========================================")

print("\nNumber of Orders With Multiple Payments:")
print(
    len(multiple_payment_orders)
)

print("\nPreview:")
print(
    multiple_payment_orders.head(10)
)

# ==========================================
# 43. PRIMARY PAYMENT TYPE
# ==========================================

primary_payment_type = (
    payments
    .sort_values(
        ["order_id", "payment_value"],
        ascending=[True, False]
    )
    .drop_duplicates(
        subset=["order_id"]
    )
    [
        ["order_id", "payment_type"]
    ]
    .rename(
        columns={
            "payment_type":
            "primary_payment_type"
        }
    )
)

print("\n==========================================")
print("PRIMARY PAYMENT TYPE")
print("==========================================")

print("\nShape:")
print(
    primary_payment_type.shape
)

print("\nPreview:")
print(
    primary_payment_type.head(10)
)

print("\nDuplicate Order IDs:")
print(
    primary_payment_type["order_id"].duplicated().sum()
)

# ==========================================
# 44. ADD PRIMARY PAYMENT TYPE
# ==========================================

payment_summary = payment_summary.merge(
    primary_payment_type,
    on="order_id",
    how="left"
)

print("\nPayment Summary After Primary Payment Type:")
print(
    payment_summary.head()
)

print("\nMissing Primary Payment Types:")
print(
    payment_summary[
        "primary_payment_type"
    ].isnull().sum()
)


# ==========================================
# 45. VERIFY ORDER WITHOUT PAYMENT
# ==========================================

print("\n==========================================")
print("VERIFY ORDER WITHOUT PAYMENT")
print("==========================================")

print(
    orders_without_payment[
        ["order_id"]
    ].merge(
        payment_summary,
        on="order_id",
        how="left"
    )
)


# ==========================================
# 46. CREATE REVIEW SUMMARY
# ==========================================

review_summary = (
    reviews
    .groupby("order_id")
    .agg(
        average_review_score=("review_score", "mean"),
        review_count=("review_id", "count"),
        average_response_time_hours=(
            "response_time_hours",
            "mean"
        ),
        comment_count=("has_comment", "sum")
    )
    .reset_index()
)

print("\n==========================================")
print("REVIEW SUMMARY")
print("==========================================")

print("\nShape:")
print(
    review_summary.shape
)

print("\nPreview:")
print(
    review_summary.head()
)

print("\nDuplicate Order IDs:")
print(
    review_summary["order_id"].duplicated().sum()
)


# ==========================================
# 47. ORDER SATISFACTION CATEGORY
# ==========================================

def classify_satisfaction(score):

    if pd.isna(score):
        return "No Review"

    elif score >= 4:
        return "Satisfied"

    elif score >= 3:
        return "Neutral"

    else:
        return "Dissatisfied"


review_summary[
    "order_satisfaction_category"
] = review_summary[
    "average_review_score"
].apply(
    classify_satisfaction
)

print("\nOrder Satisfaction Distribution:")

print(
    review_summary[
        "order_satisfaction_category"
    ].value_counts()
)

# ==========================================
# 48. ORDER COMMENT FLAG
# ==========================================

review_summary[
    "has_review_comment"
] = (
    review_summary["comment_count"] > 0
).astype(int)

print("\nReview Comment Distribution:")

print(
    review_summary[
        "has_review_comment"
    ].value_counts()
)

# ==========================================
# 49. REVIEW SUMMARY VALIDATION
# ==========================================

print("\n==========================================")
print("REVIEW SUMMARY VALIDATION")
print("==========================================")

print("\nAverage Review Score:")
print(
    review_summary[
        "average_review_score"
    ].mean()
)

print("\nMinimum Average Review Score:")
print(
    review_summary[
        "average_review_score"
    ].min()
)

print("\nMaximum Average Review Score:")
print(
    review_summary[
        "average_review_score"
    ].max()
)

print("\nTotal Review Records:")
print(
    review_summary[
        "review_count"
    ].sum()
)

print("\nDuplicate Order IDs:")
print(
    review_summary[
        "order_id"
    ].duplicated()
    .sum()
)


# ==========================================
# 50. ORDERS WITHOUT REVIEWS
# ==========================================

orders_without_reviews = orders[
    ~orders["order_id"].isin(
        review_summary["order_id"]
    )
]

print("\n==========================================")
print("ORDERS WITHOUT REVIEWS")
print("==========================================")

print("\nNumber of Orders Without Reviews:")
print(
    len(orders_without_reviews)
)

print("\nOrder Status Distribution:")
print(
    orders_without_reviews[
        "order_status"
    ].value_counts()
)

# ==========================================
# 51. CREATE MASTER ORDER DATASET
# ==========================================

master_orders = orders.copy()

print("\n==========================================")
print("MASTER DATASET - START")
print("==========================================")

print("\nInitial Shape:")
print(
    master_orders.shape
)

print("\nDuplicate Order IDs:")
print(
    master_orders["order_id"].duplicated().sum()
)


# ==========================================
# 52. MERGE ORDER ITEM SUMMARY
# ==========================================

master_orders = master_orders.merge(
    order_item_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

print("\nAfter Order Item Merge:")
print(
    master_orders.shape
)

print("\nDuplicate Order IDs:")
print(
    master_orders["order_id"].duplicated().sum()
)


# ==========================================
# 53. HANDLE ORDERS WITHOUT ITEMS
# ==========================================

item_columns = [
    "total_items",
    "total_product_price",
    "total_freight_value",
    "unique_products",
    "unique_sellers"
]

master_orders[item_columns] = (
    master_orders[item_columns]
    .fillna(0)
)

print("\nMissing Item Summary Values After Cleaning:")

print(
    master_orders[item_columns]
    .isnull()
    .sum()
)


# ==========================================
# 54. MERGE PAYMENT SUMMARY
# ==========================================

master_orders = master_orders.merge(
    payment_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

print("\nAfter Payment Merge:")
print(
    master_orders.shape
)

print("\nDuplicate Order IDs:")
print(
    master_orders["order_id"]
    .duplicated()
    .sum()
)


# ==========================================
# 55. HANDLE ORDERS WITHOUT PAYMENTS
# ==========================================

payment_numeric_columns = [
    "total_payment_value",
    "payment_count",
    "max_installments",
    "payment_types"
]

master_orders[
    payment_numeric_columns
] = master_orders[
    payment_numeric_columns
].fillna(0)

master_orders[
    "primary_payment_type"
] = master_orders[
    "primary_payment_type"
].fillna("No Payment")

print("\nMissing Payment Values After Cleaning:")

print(
    master_orders[
        payment_numeric_columns +
        ["primary_payment_type"]
    ].isnull().sum()
)


# ==========================================
# 56. MERGE REVIEW SUMMARY
# ==========================================

master_orders = master_orders.merge(
    review_summary,
    on="order_id",
    how="left",
    validate="one_to_one"
)

print("\nAfter Review Merge:")
print(
    master_orders.shape
)

print("\nDuplicate Order IDs:")
print(
    master_orders["order_id"]
    .duplicated()
    .sum()
)


# ==========================================
# 57. HANDLE ORDERS WITHOUT REVIEWS
# ==========================================

master_orders[
    "review_count"
] = master_orders[
    "review_count"
].fillna(0)

master_orders[
    "comment_count"
] = master_orders[
    "comment_count"
].fillna(0)

master_orders[
    "has_review_comment"
] = master_orders[
    "has_review_comment"
].fillna(0)

master_orders[
    "order_satisfaction_category"
] = master_orders[
    "order_satisfaction_category"
].fillna("No Review")

print("\nReview Missing Values After Cleaning:")

print(
    master_orders[
        [
            "review_count",
            "comment_count",
            "has_review_comment",
            "order_satisfaction_category"
        ]
    ].isnull().sum()
)


# ==========================================
# 58. MASTER DATASET VALIDATION
# ==========================================

print("\n==========================================")
print("MASTER DATASET VALIDATION")
print("==========================================")

print("\nFinal Shape:")
print(
    master_orders.shape
)

print("\nDuplicate Order IDs:")
print(
    master_orders["order_id"]
    .duplicated()
    .sum()
)

print("\nUnique Order IDs:")
print(
    master_orders["order_id"].nunique()
)

print("\nTotal Rows:")
print(
    len(master_orders)
)

# ==========================================
# 59. MASTER MISSING VALUE CHECK
# ==========================================

print("\n==========================================")
print("MASTER MISSING VALUES")
print("==========================================")

missing_master = (
    master_orders
    .isnull()
    .sum()
)

print(
    missing_master[
        missing_master > 0
    ]
)


# ==========================================
# 60. MASTER DATASET COLUMNS
# ==========================================

print("\n==========================================")
print("MASTER DATASET COLUMNS")
print("==========================================")

print(
    master_orders.columns.tolist()
)

print("\nNumber Of Columns:")
print(
    len(master_orders.columns)
)


# ==========================================
# 61. MASTER DATASET PREVIEW
# ==========================================

print("\n==========================================")
print("MASTER DATASET PREVIEW")
print("==========================================")

print(
    master_orders.head()
)


# ==========================================
# 62. ANALYZE MISSING APPROVAL DATES
# ==========================================

missing_approval = master_orders[
    master_orders["order_approved_at"].isna()
]

print("\n==========================================")
print("MISSING ORDER APPROVAL DATES")
print("==========================================")

print("\nCount:")
print(
    len(missing_approval)
)

print("\nOrder Status:")
print(
    missing_approval[
        "order_status"
    ].value_counts()
)


# ==========================================
# 63. ANALYZE MISSING CARRIER DATES
# ==========================================

missing_carrier = master_orders[
    master_orders[
        "order_delivered_carrier_date"
    ].isna()
]

print("\n==========================================")
print("MISSING CARRIER DELIVERY DATES")
print("==========================================")

print("\nCount:")
print(
    len(missing_carrier)
)

print("\nOrder Status:")
print(
    missing_carrier[
        "order_status"
    ].value_counts()
)


# ==========================================
# 64. ANALYZE MISSING CUSTOMER DELIVERY DATES
# ==========================================

missing_delivery = master_orders[
    master_orders[
        "order_delivered_customer_date"
    ].isna()
]

print("\n==========================================")
print("MISSING CUSTOMER DELIVERY DATES")
print("==========================================")

print("\nCount:")
print(
    len(missing_delivery)
)

print("\nOrder Status:")
print(
    missing_delivery[
        "order_status"
    ].value_counts()
)


# ==========================================
# 65. DELIVERY METRIC CONSISTENCY
# ==========================================

print("\n==========================================")
print("DELIVERY METRIC CONSISTENCY")
print("==========================================")

print("\nMissing Delivery Days:")
print(
    master_orders[
        "delivery_days"
    ].isna().sum()
)

print("\nMissing Delivery Delay Days:")
print(
    master_orders[
        "delivery_delay_days"
    ].isna().sum()
)

print("\nDifference In Missing Counts:")
print(
    master_orders[
        "delivery_days"
    ].isna().sum()
    -
    master_orders[
        "delivery_delay_days"
    ].isna().sum()
)


# ==========================================
# 66. ANALYZE MISSING REVIEW METRICS
# ==========================================

missing_reviews = master_orders[
    master_orders[
        "average_review_score"
    ].isna()
]

print("\n==========================================")
print("MISSING REVIEW METRICS")
print("==========================================")

print("\nOrders Without Reviews:")
print(
    len(missing_reviews)
)

print("\nMissing Average Review Score:")
print(
    master_orders[
        "average_review_score"
    ].isna().sum()
)

print("\nMissing Response Time:")
print(
    master_orders[
        "average_response_time_hours"
    ].isna().sum()
)

print("\nOrder Status:")
print(
    missing_reviews[
        "order_status"
    ].value_counts()
)


# ==========================================
# 67. REVIEW MISSING VALUE CONSISTENCY
# ==========================================

review_score_missing = (
    master_orders[
        "average_review_score"
    ].isna()
)

response_time_missing = (
    master_orders[
        "average_response_time_hours"
    ].isna()
)

print("\n==========================================")
print("REVIEW MISSING VALUE CONSISTENCY")
print("==========================================")

print("\nBoth Missing:")
print(
    (
        review_score_missing
        &
        response_time_missing
    ).sum()
)

print("\nScore Missing Only:")
print(
    (
        review_score_missing
        &
        ~response_time_missing
    ).sum()
)

print("\nResponse Time Missing Only:")
print(
    (
        response_time_missing
        &
        ~review_score_missing
    ).sum()
)

# ==========================================
# 68. DELIVERY DATE QUALITY CHECK
# ==========================================

delivery_date_missing_by_status = (
    master_orders[
        master_orders[
            "order_delivered_customer_date"
        ].isna()
    ]
    ["order_status"]
    .value_counts()
)

print("\n==========================================")
print("MISSING DELIVERY DATE BY STATUS")
print("==========================================")

print(
    delivery_date_missing_by_status
)


# ==========================================
# 69. INVESTIGATE DELIVERED ORDERS
# WITHOUT CUSTOMER DELIVERY DATE
# ==========================================

delivered_missing_customer_date = master_orders[
    (master_orders["order_status"] == "delivered") &
    (master_orders["order_delivered_customer_date"].isna())
]

print("\n==========================================")
print("DELIVERED ORDERS WITHOUT CUSTOMER DELIVERY DATE")
print("==========================================")

print("\nCount:")
print(
    len(delivered_missing_customer_date)
)

print("\nRecords:")
print(
    delivered_missing_customer_date[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ]
)


# ==========================================
# 70. INVESTIGATE DELIVERED ORDERS
# WITHOUT CARRIER DATE
# ==========================================

delivered_missing_carrier_date = master_orders[
    (master_orders["order_status"] == "delivered") &
    (master_orders["order_delivered_carrier_date"].isna())
]

print("\n==========================================")
print("DELIVERED ORDERS WITHOUT CARRIER DATE")
print("==========================================")

print("\nCount:")
print(
    len(delivered_missing_carrier_date)
)

print("\nRecords:")
print(
    delivered_missing_carrier_date[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ]
)


# ==========================================
# 71. INVESTIGATE DELIVERED ORDERS
# WITHOUT APPROVAL DATE
# ==========================================

delivered_missing_approval = master_orders[
    (master_orders["order_status"] == "delivered") &
    (master_orders["order_approved_at"].isna())
]

print("\n==========================================")
print("DELIVERED ORDERS WITHOUT APPROVAL DATE")
print("==========================================")

print("\nCount:")
print(
    len(delivered_missing_approval)
)

print("\nRecords:")
print(
    delivered_missing_approval[
        [
            "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date",
            "total_items",
            "total_payment_value"
        ]
    ]
)

# ==========================================
# 72. DELIVERED ORDER TIMELINE CHECK
# ==========================================

print("\n==========================================")
print("DELIVERED ORDER TIMELINE CHECK")
print("==========================================")

delivered = master_orders[
    master_orders["order_status"] == "delivered"
].copy()

print("\nTotal Delivered Orders:")
print(len(delivered))


# ------------------------------------------
# Approval Before Purchase
# ------------------------------------------

approval_before_purchase = delivered[
    delivered["order_approved_at"] <
    delivered["order_purchase_timestamp"]
]

print("\nApproval Before Purchase:")
print(len(approval_before_purchase))


# ------------------------------------------
# Carrier Before Approval
# ------------------------------------------

carrier_before_approval = delivered[
    delivered["order_delivered_carrier_date"] <
    delivered["order_approved_at"]
]

print("\nCarrier Before Approval:")
print(len(carrier_before_approval))


# ------------------------------------------
# Customer Delivery Before Carrier
# ------------------------------------------

customer_before_carrier = delivered[
    delivered["order_delivered_customer_date"] <
    delivered["order_delivered_carrier_date"]
]

print("\nCustomer Delivery Before Carrier:")
print(len(customer_before_carrier))


# ------------------------------------------
# Customer Delivery Before Purchase
# ------------------------------------------

delivery_before_purchase = delivered[
    delivered["order_delivered_customer_date"] <
    delivered["order_purchase_timestamp"]
]

print("\nCustomer Delivery Before Purchase:")
print(len(delivery_before_purchase))


# ==========================================
# ESTIMATED DELIVERY DATE CHECK
# ==========================================

delivery_after_estimate = delivered[
    delivered["order_delivered_customer_date"] >
    delivered["order_estimated_delivery_date"]
]

print("\nDelivery After Estimated Date:")
print(
    len(delivery_after_estimate)
)


# ==========================================
# NEGATIVE DELIVERY METRIC CHECK
# ==========================================

negative_delivery_days = master_orders[
    master_orders["delivery_days"] < 0
]

negative_delivery_delay = master_orders[
    master_orders["delivery_delay_days"] < 0
]

print("\nNegative Delivery Days:")
print(
    len(negative_delivery_days)
)

print("\nNegative Delivery Delay Days:")
print(
    len(negative_delivery_delay)
)



# ==========================================
# 73. CREATE DATA QUALITY FLAGS
# ==========================================

master_orders["missing_approval_flag"] = (
    master_orders["order_approved_at"].isna()
).astype(int)

master_orders["missing_carrier_date_flag"] = (
    master_orders[
        "order_delivered_carrier_date"
    ].isna()
).astype(int)

master_orders["missing_customer_delivery_flag"] = (
    master_orders[
        "order_delivered_customer_date"
    ].isna()
).astype(int)

master_orders["missing_review_flag"] = (
    master_orders[
        "average_review_score"
    ].isna()
).astype(int)


# Delivered order with missing delivery date
master_orders["delivery_date_anomaly_flag"] = (
    (master_orders["order_status"] == "delivered") &
    (
        master_orders[
            "order_delivered_customer_date"
        ].isna()
    )
).astype(int)


# Delivered order with missing approval date
master_orders["approval_date_anomaly_flag"] = (
    (master_orders["order_status"] == "delivered") &
    (
        master_orders[
            "order_approved_at"
        ].isna()
    )
).astype(int)


# Delivered order with missing carrier date
master_orders["carrier_date_anomaly_flag"] = (
    (master_orders["order_status"] == "delivered") &
    (
        master_orders[
            "order_delivered_carrier_date"
        ].isna()
    )
).astype(int)


print("\n==========================================")
print("DATA QUALITY FLAGS")
print("==========================================")

print("\nMissing Approval:")
print(
    master_orders[
        "missing_approval_flag"
    ].value_counts()
)

print("\nMissing Carrier Date:")
print(
    master_orders[
        "missing_carrier_date_flag"
    ].value_counts()
)

print("\nMissing Customer Delivery:")
print(
    master_orders[
        "missing_customer_delivery_flag"
    ].value_counts()
)

print("\nMissing Review:")
print(
    master_orders[
        "missing_review_flag"
    ].value_counts()
)

print("\nDelivered + Missing Approval:")
print(
    master_orders[
        "approval_date_anomaly_flag"
    ].sum()
)

print("\nDelivered + Missing Carrier:")
print(
    master_orders[
        "carrier_date_anomaly_flag"
    ].sum()
)

print("\nDelivered + Missing Customer Delivery:")
print(
    master_orders[
        "delivery_date_anomaly_flag"
    ].sum()
)


# ==========================================
# 77. INVESTIGATE CARRIER BEFORE APPROVAL
# ==========================================

carrier_before_approval_records = master_orders[
    master_orders[
        "order_delivered_carrier_date"
    ] <
    master_orders[
        "order_approved_at"
    ]
]

print("\n==========================================")
print("CARRIER BEFORE APPROVAL INVESTIGATION")
print("==========================================")

print("\nCount:")
print(
    len(carrier_before_approval_records)
)

print("\nRecords:")
print(
    carrier_before_approval_records[
        [
            "order_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].head(20)
)


# ==========================================
# 78. INVESTIGATE CUSTOMER BEFORE CARRIER
# ==========================================

customer_before_carrier_records = master_orders[
    master_orders[
        "order_delivered_customer_date"
    ] <
    master_orders[
        "order_delivered_carrier_date"
    ]
]

print("\n==========================================")
print("CUSTOMER DELIVERY BEFORE CARRIER")
print("==========================================")

print("\nCount:")
print(
    len(customer_before_carrier_records)
)

print("\nRecords:")
print(
    customer_before_carrier_records[
        [
            "order_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ]
)


# ==========================================
# 79. VALIDATE COMPLETE TIMELINES ONLY
# ==========================================

complete_approval_carrier = master_orders[
    master_orders[
        "order_approved_at"
    ].notna()
    &
    master_orders[
        "order_delivered_carrier_date"
    ].notna()
]

complete_carrier_delivery = master_orders[
    master_orders[
        "order_delivered_carrier_date"
    ].notna()
    &
    master_orders[
        "order_delivered_customer_date"
    ].notna()
]

approval_before_purchase_valid = (
    complete_approval_carrier[
        complete_approval_carrier[
            "order_approved_at"
        ] <
        complete_approval_carrier[
            "order_purchase_timestamp"
        ]
    ]
)

carrier_before_approval_valid = (
    complete_approval_carrier[
        complete_approval_carrier[
            "order_delivered_carrier_date"
        ] <
        complete_approval_carrier[
            "order_approved_at"
        ]
    ]
)

customer_before_carrier_valid = (
    complete_carrier_delivery[
        complete_carrier_delivery[
            "order_delivered_customer_date"
        ] <
        complete_carrier_delivery[
            "order_delivered_carrier_date"
        ]
    ]
)

customer_before_purchase_valid = (
    master_orders[
        master_orders[
            "order_delivered_customer_date"
        ].notna()
    ]
)

customer_before_purchase_valid = (
    customer_before_purchase_valid[
        customer_before_purchase_valid[
            "order_delivered_customer_date"
        ] <
        customer_before_purchase_valid[
            "order_purchase_timestamp"
        ]
    ]
)

print("\n==========================================")
print("COMPLETE TIMELINE VALIDATION")
print("==========================================")

print("\nApproval Before Purchase:")
print(
    len(approval_before_purchase_valid)
)

print("\nCarrier Before Approval:")
print(
    len(carrier_before_approval_valid)
)

print("\nCustomer Before Carrier:")
print(
    len(customer_before_carrier_valid)
)

print("\nCustomer Before Purchase:")
print(
    len(customer_before_purchase_valid)
)


# ==========================================
# 80. TIMELINE QUALITY FLAGS
# ==========================================

master_orders["carrier_before_approval_flag"] = (
    master_orders["order_approved_at"].notna()
    &
    master_orders["order_delivered_carrier_date"].notna()
    &
    (
        master_orders["order_delivered_carrier_date"]
        <
        master_orders["order_approved_at"]
    )
).astype(int)


master_orders["customer_before_carrier_flag"] = (
    master_orders["order_delivered_carrier_date"].notna()
    &
    master_orders["order_delivered_customer_date"].notna()
    &
    (
        master_orders["order_delivered_customer_date"]
        <
        master_orders["order_delivered_carrier_date"]
    )
).astype(int)


master_orders["timeline_anomaly_flag"] = (
    (
        master_orders["carrier_before_approval_flag"] == 1
    )
    |
    (
        master_orders["customer_before_carrier_flag"] == 1
    )
).astype(int)


print("\n==========================================")
print("TIMELINE QUALITY FLAGS")
print("==========================================")

print("\nCarrier Before Approval:")
print(
    master_orders["carrier_before_approval_flag"].value_counts()
)

print("\nCustomer Before Carrier:")
print(
    master_orders["customer_before_carrier_flag"].value_counts()
)

print("\nTotal Timeline Anomalies:")
print(
    master_orders["timeline_anomaly_flag"].value_counts()
)



# ==========================================
# 81. VALID DELIVERY TIMELINE FLAG
# ==========================================

master_orders["valid_delivery_timeline_flag"] = (
    master_orders["order_purchase_timestamp"].notna()
    &
    master_orders["order_approved_at"].notna()
    &
    master_orders["order_delivered_carrier_date"].notna()
    &
    master_orders["order_delivered_customer_date"].notna()
    &
    (
        master_orders["order_approved_at"]
        >=
        master_orders["order_purchase_timestamp"]
    )
    &
    (
        master_orders["order_delivered_carrier_date"]
        >=
        master_orders["order_approved_at"]
    )
    &
    (
        master_orders["order_delivered_customer_date"]
        >=
        master_orders["order_delivered_carrier_date"]
    )
).astype(int)


print("\n==========================================")
print("VALID DELIVERY TIMELINE")
print("==========================================")

print(
    master_orders[
        "valid_delivery_timeline_flag"
    ].value_counts()
)


# ==========================================
# 82. FINAL DATA QUALITY SUMMARY
# ==========================================

quality_summary = pd.DataFrame({
    "quality_check": [
        "Duplicate Order IDs",
        "Duplicate Product IDs",
        "Duplicate Seller IDs",
        "Duplicate Review IDs",
        "Missing Approval Dates",
        "Missing Carrier Dates",
        "Missing Customer Delivery Dates",
        "Orders Without Reviews",
        "Carrier Before Approval",
        "Customer Before Carrier",
        "Timeline Anomalies",
        "Valid Delivery Timelines"
    ],
    
    "count": [
        master_orders["order_id"].duplicated().sum(),
        products["product_id"].duplicated().sum(),
        sellers["seller_id"].duplicated().sum(),
        reviews["review_id"].duplicated().sum(),
        master_orders["order_approved_at"].isna().sum(),
        master_orders["order_delivered_carrier_date"].isna().sum(),
        master_orders["order_delivered_customer_date"].isna().sum(),
        master_orders["average_review_score"].isna().sum(),
        master_orders["carrier_before_approval_flag"].sum(),
        master_orders["customer_before_carrier_flag"].sum(),
        master_orders["timeline_anomaly_flag"].sum(),
        master_orders["valid_delivery_timeline_flag"].sum()
    ]
})

print("\n==========================================")
print("FINAL DATA QUALITY SUMMARY")
print("==========================================")

print(quality_summary)



# ==========================================
# 83. SAVE MASTER DATASET
# ==========================================

master_path = "Data set/processed/master_orders.csv"

master_orders.to_csv(
    master_path,
    index=False
)

print("\n==========================================")
print("MASTER DATASET SAVED")
print("==========================================")

print("Path:")
print(master_path)

print("\nShape:")
print(master_orders.shape)


# ==========================================
# 84. FINAL MASTER VALIDATION
# ==========================================

print("\n==========================================")
print("FINAL MASTER DATASET VALIDATION")
print("==========================================")

print("\nShape:")
print(master_orders.shape)

print("\nDuplicate Order IDs:")
print(
    master_orders["order_id"].duplicated().sum()
)

print("\nUnique Order IDs:")
print(
    master_orders["order_id"].nunique()
)

print("\nMissing Values:")
print(
    master_orders.isna().sum()
)

print("\nTimeline Anomalies:")
print(
    master_orders["timeline_anomaly_flag"].sum()
)

print("\nValid Delivery Timelines:")
print(
    master_orders["valid_delivery_timeline_flag"].sum()
)