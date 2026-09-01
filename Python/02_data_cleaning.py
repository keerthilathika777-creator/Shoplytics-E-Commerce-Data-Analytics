import pandas as pd
import numpy as np
import os


# ==========================================
# 1. PATHS
# ==========================================

RAW_PATH = "Data set/raw"
PROCESSED_PATH = "Data set/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)


# ==========================================
# 2. LOAD ORDERS DATA
# ==========================================

orders = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_orders_dataset.csv"
    )
)


# ==========================================
# 3. INITIAL DATA INSPECTION
# ==========================================

print("==========================================")
print("INITIAL ORDERS DATA")
print("==========================================")

print("\nOrders Shape:")
print(orders.shape)

print("\nOrders Columns:")
print(orders.columns.tolist())

print("\nOriginal Data Types:")
print(orders.dtypes)

print("\nMissing Values:")
print(orders.isnull().sum())

print("\nDuplicate Rows:")
print(orders.duplicated().sum())


# ==========================================
# 4. CONVERT DATE COLUMNS
# ==========================================

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for col in date_columns:
    orders[col] = pd.to_datetime(
        orders[col],
        errors="coerce"
    )


# Check that conversion worked
print("\n==========================================")
print("DATE CONVERSION CHECK")
print("==========================================")

print(orders[date_columns].dtypes)


# ==========================================
# 5. REMOVE DUPLICATE ORDERS
# ==========================================

duplicate_order_ids = (
    orders["order_id"].duplicated().sum()
)

print("\nDuplicate Order IDs Before Cleaning:")
print(duplicate_order_ids)

orders = orders.drop_duplicates(
    subset="order_id"
)

print("Duplicate Order IDs After Cleaning:")
print(
    orders["order_id"].duplicated().sum()
)


# ==========================================
# 6. CHECK INVALID DELIVERY DATES
# ==========================================

invalid_delivery = (
    orders["order_delivered_customer_date"]
    < orders["order_purchase_timestamp"]
)

print("\nInvalid Delivery Dates:")
print(invalid_delivery.sum())

# Remove invalid delivery records
orders = orders[~invalid_delivery]


# ==========================================
# 7. CREATE DELIVERY FEATURES
# ==========================================

# Number of days from purchase to delivery
orders["delivery_days"] = (
    orders["order_delivered_customer_date"]
    - orders["order_purchase_timestamp"]
).dt.days


# Number of days early/late compared with estimate
orders["delivery_delay_days"] = (
    orders["order_delivered_customer_date"]
    - orders["order_estimated_delivery_date"]
).dt.days


# Delivery status
orders["delivery_status"] = np.where(
    orders["order_delivered_customer_date"].isna(),
    "Not Delivered",
    np.where(
        orders["delivery_delay_days"] > 0,
        "Late",
        "On Time"
    )
)


# ==========================================
# 8. CREATE TIME FEATURES
# ==========================================

orders["purchase_year"] = (
    orders["order_purchase_timestamp"].dt.year
)

orders["purchase_month"] = (
    orders["order_purchase_timestamp"].dt.month
)

orders["purchase_month_name"] = (
    orders["order_purchase_timestamp"].dt.month_name()
)

orders["purchase_quarter"] = (
    orders["order_purchase_timestamp"].dt.quarter
)

orders["purchase_date"] = (
    orders["order_purchase_timestamp"].dt.date
)


# ==========================================
# 9. FINAL DATA QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL ORDERS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(orders.shape)

print("\nFinal Columns:")
print(orders.columns.tolist())

print("\nFinal Data Types:")
print(orders.dtypes)

print("\nMissing Values:")
print(orders.isnull().sum())

print("\nDuplicate Order IDs:")
print(
    orders["order_id"].duplicated().sum()
)

print("\nOrder Status Distribution:")
print(
    orders["order_status"].value_counts()
)

print("\nDelivery Status Distribution:")
print(
    orders["delivery_status"].value_counts()
)

print("\nCleaned Data Preview:")
print(orders.head())


# ==========================================
# 10. SAVE CLEANED DATA
# ==========================================

output_file = os.path.join(
    PROCESSED_PATH,
    "clean_orders.csv"
)

orders.to_csv(
    output_file,
    index=False
)


# ==========================================
# 11. SUCCESS MESSAGE
# ==========================================

print("\n==========================================")
print("SUCCESS")
print("==========================================")

print(
    f"Cleaned orders saved to: {output_file}"
)

# ==========================================
# 12. LOAD CUSTOMERS DATA
# ==========================================

customers = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_customers_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL CUSTOMERS DATA")
print("==========================================")

print("\nCustomers Shape:")
print(customers.shape)

print("\nCustomers Columns:")
print(customers.columns.tolist())

print("\nCustomers Data Types:")
print(customers.dtypes)

print("\nMissing Values:")
print(customers.isnull().sum())

print("\nDuplicate Rows:")
print(customers.duplicated().sum())

# ==========================================
# 13. CHECK CUSTOMER ID DUPLICATES
# ==========================================

print("\nDuplicate Customer IDs:")
print(
    customers["customer_id"].duplicated().sum()
)

print("\nUnique Customer IDs:")
print(
    customers["customer_id"].nunique()
)

print("\nUnique Customer Unique IDs:")
print(
    customers["customer_unique_id"].nunique()
)

# ==========================================
# 14. MISSING VALUE ANALYSIS
# ==========================================

missing_customers = customers.isnull().sum()

print("\nMissing Value Report:")
print(
    missing_customers[
        missing_customers > 0
    ]
)

# ==========================================
# 15. CLEAN TEXT COLUMNS
# ==========================================

customers["customer_city"] = (
    customers["customer_city"]
    .astype(str)
    .str.strip()
    .str.lower()
)

customers["customer_state"] = (
    customers["customer_state"]
    .astype(str)
    .str.strip()
    .str.upper()
)

# ==========================================
# 16. CLEAN ZIP CODE
# ==========================================

customers["customer_zip_code_prefix"] = (
    customers["customer_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

# ==========================================
# 17. CREATE LOCATION FEATURE
# ==========================================

customers["customer_location"] = (
    customers["customer_city"]
    + ", "
    + customers["customer_state"]
)

# ==========================================
# 18. REMOVE EXACT DUPLICATES
# ==========================================

customers = customers.drop_duplicates()

print("\nDuplicate Rows After Cleaning:")
print(customers.duplicated().sum())

# ==========================================
# 19. FINAL CUSTOMERS DATA QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL CUSTOMERS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(customers.shape)

print("\nFinal Columns:")
print(customers.columns.tolist())

print("\nFinal Missing Values:")
print(customers.isnull().sum())

print("\nDuplicate Rows:")
print(customers.duplicated().sum())

print("\nDuplicate Customer IDs:")
print(customers["customer_id"].duplicated().sum())

print("\nUnique Customers:")
print(customers["customer_unique_id"].nunique())

print("\nCustomer State Distribution:")
print(customers["customer_state"].value_counts().head(10))

print("\nCleaned Customers Preview:")
print(customers.head())

# ==========================================
# 20. SAVE CLEANED CUSTOMERS DATA
# ==========================================

customer_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_customers.csv"
)

customers.to_csv(
    customer_output_file,
    index=False
)

print("\n==========================================")
print("CUSTOMERS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned customers saved to: {customer_output_file}"
)

# ==========================================
# 21. LOAD ORDER ITEMS DATA
# ==========================================

order_items = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_order_items_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL ORDER ITEMS DATA")
print("==========================================")

print("\nOrder Items Shape:")
print(order_items.shape)

print("\nOrder Items Columns:")
print(order_items.columns.tolist())

print("\nOrder Items Data Types:")
print(order_items.dtypes)

print("\nMissing Values:")
print(order_items.isnull().sum())

print("\nDuplicate Rows:")
print(order_items.duplicated().sum())

# ==========================================
# 22. CHECK ORDER ITEM ID DUPLICATES
# ==========================================

duplicate_items = order_items.duplicated(
    subset=["order_id", "order_item_id"]
)

print("\nDuplicate Order + Item IDs:")
print(duplicate_items.sum())

# ==========================================
# 23. CONVERT SHIPPING DATE
# ==========================================

order_items["shipping_limit_date"] = pd.to_datetime(
    order_items["shipping_limit_date"],
    errors="coerce"
)

print("\nShipping Date Data Type:")
print(order_items["shipping_limit_date"].dtype)

# ==========================================
# 24. CHECK NUMERICAL VALUES
# ==========================================

print("\nPrice Statistics:")
print(order_items["price"].describe())

print("\nFreight Statistics:")
print(order_items["freight_value"].describe())

# ==========================================
# 25. CHECK INVALID PRICES
# ==========================================

negative_prices = (
    order_items["price"] < 0
).sum()

zero_prices = (
    order_items["price"] == 0
).sum()

print("\nNegative Prices:")
print(negative_prices)

print("\nZero Prices:")
print(zero_prices)

# ==========================================
# 26. CHECK INVALID FREIGHT
# ==========================================

negative_freight = (
    order_items["freight_value"] < 0
).sum()

print("\nNegative Freight Values:")
print(negative_freight)


# ==========================================
# 27. CREATE BUSINESS FEATURES
# ==========================================

order_items["total_item_value"] = (
    order_items["price"]
    + order_items["freight_value"]
)


# ==========================================
# 28. CREATE TIME FEATURES
# ==========================================

order_items["shipping_year"] = (
    order_items["shipping_limit_date"].dt.year
)

order_items["shipping_month"] = (
    order_items["shipping_limit_date"].dt.month
)

order_items["shipping_month_name"] = (
    order_items["shipping_limit_date"].dt.month_name()
)


# ==========================================
# 29. FINAL ORDER ITEMS QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL ORDER ITEMS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(order_items.shape)

print("\nFinal Columns:")
print(order_items.columns.tolist())

print("\nFinal Missing Values:")
print(order_items.isnull().sum())

print("\nDuplicate Order + Item IDs:")
print(
    order_items.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()
)

print("\nNegative Prices:")
print(
    (order_items["price"] < 0).sum()
)

print("\nNegative Freight:")
print(
    (order_items["freight_value"] < 0).sum()
)

print("\nCleaned Order Items Preview:")
print(order_items.head())


# ==========================================
# 30. SAVE CLEANED ORDER ITEMS
# ==========================================

order_items_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_order_items.csv"
)

order_items.to_csv(
    order_items_output_file,
    index=False
)

print("\n==========================================")
print("ORDER ITEMS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned order items saved to: "
    f"{order_items_output_file}"
)


# ==========================================
# 31. LOAD ORDER PAYMENTS DATA
# ==========================================

payments = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_order_payments_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL ORDER PAYMENTS DATA")
print("==========================================")

print("\nPayments Shape:")
print(payments.shape)

print("\nPayments Columns:")
print(payments.columns.tolist())

print("\nPayments Data Types:")
print(payments.dtypes)

print("\nMissing Values:")
print(payments.isnull().sum())

print("\nDuplicate Rows:")
print(payments.duplicated().sum())

# ==========================================
# 32. CHECK PAYMENT DUPLICATES
# ==========================================

duplicate_payments = payments.duplicated(
    subset=[
        "order_id",
        "payment_sequential"
    ]
)

print("\nDuplicate Order + Payment Sequence:")
print(duplicate_payments.sum())

# ==========================================
# 33. PAYMENT MISSING VALUE ANALYSIS
# ==========================================

missing_payments = payments.isnull().sum()

print("\nPayment Missing Value Report:")

print(
    missing_payments[
        missing_payments > 0
    ]
)

# ==========================================
# 34. PAYMENT TYPE ANALYSIS
# ==========================================

print("\nPayment Types:")
print(
    payments["payment_type"].value_counts()
)

# ==========================================
# 35. INSTALLMENT ANALYSIS
# ==========================================

print("\nPayment Installment Statistics:")
print(
    payments["payment_installments"].describe()
)


invalid_installments = (
    payments["payment_installments"] <= 0
)

print("\nInvalid Installments:")
print(
    invalid_installments.sum()
)


# ==========================================
# 58A. INSPECT INVALID INSTALLMENTS
# ==========================================

invalid_installment_rows = payments[
    payments["payment_installments"] <= 0
]

print("\nInvalid Installment Records:")
print(
    invalid_installment_rows[
        [
            "order_id",
            "payment_sequential",
            "payment_type",
            "payment_installments",
            "payment_value"
        ]
    ]
)


# ==========================================
# 35. FIX INVALID INSTALLMENTS
# ==========================================

invalid_installments = (
    payments["payment_installments"] <= 0
)

print("\nInvalid Installments Before Fix:")
print(
    invalid_installments.sum()
)

# Treat invalid installment values as one-time payments
payments.loc[
    invalid_installments,
    "payment_installments"
] = 1

print("\nInvalid Installments After Fix:")
print(
    (payments["payment_installments"] <= 0).sum()
)

# ==========================================
# 36. PAYMENT VALUE ANALYSIS
# ==========================================

print("\nPayment Value Statistics:")
print(
    payments["payment_value"].describe()
)

# ==========================================
# 37. CHECK INVALID PAYMENT VALUES
# ==========================================

negative_payment = (
    payments["payment_value"] < 0
)

zero_payment = (
    payments["payment_value"] == 0
)

print("\nNegative Payment Values:")
print(
    negative_payment.sum()
)

print("\nZero Payment Values:")
print(
    zero_payment.sum()
)


# ==========================================
# 60A. INSPECT ZERO PAYMENT RECORDS
# ==========================================

zero_payment_rows = payments[
    payments["payment_value"] == 0
]

print("\nZero Payment Records:")
print(
    zero_payment_rows[
        [
            "order_id",
            "payment_sequential",
            "payment_type",
            "payment_installments",
            "payment_value"
        ]
    ]
)

# ==========================================
# 38. FLAG ZERO-VALUE PAYMENTS
# ==========================================

payments["zero_payment_flag"] = np.where(
    payments["payment_value"] == 0,
    1,
    0
)

print("\nZero Payment Flag Distribution:")
print(
    payments["zero_payment_flag"].value_counts()
)

# ==========================================
# 39. CHECK UNDEFINED PAYMENT TYPES
# ==========================================

undefined_payments = (
    payments["payment_type"] == "not_defined"
)

print("\nUndefined Payment Type Records:")
print(
    undefined_payments.sum()
)


# ==========================================
# 40. CREATE INSTALLMENT CATEGORY
# ==========================================

payments["installment_category"] = np.select(
    [
        payments["payment_installments"] == 1,
        payments["payment_installments"].between(2, 3),
        payments["payment_installments"].between(4, 6),
        payments["payment_installments"] > 6
    ],
    [
        "One-time",
        "Short-term",
        "Medium-term",
        "Long-term"
    ],
    default="Unknown"
)

# ==========================================
# 41. CALCULATE ORDER PAYMENT TOTAL
# ==========================================

order_payment_total = (
    payments
    .groupby("order_id")["payment_value"]
    .transform("sum")
)

payments["payment_share"] = np.where(
    order_payment_total > 0,
    payments["payment_value"] / order_payment_total,
    0
)

# ==========================================
# 42. PAYMENT SHARE CHECK
# ==========================================

print("\nPayment Share Statistics:")
print(
    payments["payment_share"].describe()
)

print("\nPayment Share Missing Values:")
print(
    payments["payment_share"].isnull().sum()
)


# ==========================================
# 43. FINAL PAYMENTS DATA QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL PAYMENTS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(payments.shape)

print("\nFinal Columns:")
print(payments.columns.tolist())

print("\nFinal Missing Values:")
print(payments.isnull().sum())

print("\nDuplicate Order + Payment Sequence:")
print(
    payments.duplicated(
        subset=[
            "order_id",
            "payment_sequential"
        ]
    ).sum()
)

print("\nInvalid Installments:")
print(
    (payments["payment_installments"] <= 0).sum()
)

print("\nNegative Payment Values:")
print(
    (payments["payment_value"] < 0).sum()
)

print("\nZero Payment Values:")
print(
    (payments["payment_value"] == 0).sum()
)

print("\nPayment Types:")
print(
    payments["payment_type"].value_counts()
)

print("\nInstallment Categories:")
print(
    payments["installment_category"].value_counts()
)

print("\nCleaned Payments Preview:")
print(payments.head())


# ==========================================
# 44. SAVE CLEANED PAYMENTS DATA
# ==========================================

payments_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_payments.csv"
)

payments.to_csv(
    payments_output_file,
    index=False
)

print("\n==========================================")
print("PAYMENTS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned payments saved to: "
    f"{payments_output_file}"
)

# ==========================================
# 45. LOAD PRODUCTS DATA
# ==========================================

products = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_products_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL PRODUCTS DATA")
print("==========================================")

print("\nProducts Shape:")
print(products.shape)

print("\nProducts Columns:")
print(products.columns.tolist())

print("\nProducts Data Types:")
print(products.dtypes)

print("\nMissing Values:")
print(products.isnull().sum())

print("\nDuplicate Rows:")
print(products.duplicated().sum())


# ==========================================
# 46. HANDLE MISSING PRODUCT CATEGORIES
# ==========================================

products["product_category_name"] = (
    products["product_category_name"]
    .fillna("Unknown")
    .astype(str)
    .str.strip()
    .str.lower()
)

print("\nMissing Product Categories After Cleaning:")
print(
    products["product_category_name"].isnull().sum()
)

# ==========================================
# 47. INSPECT MISSING PRODUCT DIMENSIONS
# ==========================================

missing_dimensions = products[
    products[
        [
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].isnull().any(axis=1)
]

print("\nProducts With Missing Dimensions:")
print(missing_dimensions)

# ==========================================
# 48. IMPUTE MISSING PRODUCT DIMENSIONS
# ==========================================

dimension_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for col in dimension_columns:
    products[col] = (
        products.groupby("product_category_name")[col]
        .transform(
            lambda x: x.fillna(x.median())
        )
    )


    # ==========================================
# 49. CHECK REMAINING DIMENSION MISSING VALUES
# ==========================================

print("\nRemaining Missing Dimensions:")

print(
    products[dimension_columns].isnull().sum()
)

# ==========================================
# 50. GLOBAL MEDIAN FALLBACK
# ==========================================

for col in dimension_columns:
    products[col] = products[col].fillna(
        products[col].median()
    )

    print("\nMissing Dimensions After Imputation:")

print(
    products[dimension_columns].isnull().sum()
)

# ==========================================
# 51. CLEAN PRODUCT CATEGORY
# ==========================================

products["product_category_name"] = (
    products["product_category_name"]
    .astype(str)
    .str.strip()
    .str.lower()
)

# ==========================================
# 52. PRODUCT CATEGORY ANALYSIS
# ==========================================

print("\nTop 20 Product Categories:")

print(
    products["product_category_name"]
    .value_counts()
    .head(20)
)


# ==========================================
# 53. CHECK INVALID PRODUCT DIMENSIONS
# ==========================================

for col in dimension_columns:
    print(
        f"\nNegative values in {col}:"
    )

    print(
        (products[col] < 0).sum()
    )

    # ==========================================
# 54. CHECK ZERO PRODUCT DIMENSIONS
# ==========================================

for col in dimension_columns:
    print(
        f"\nZero values in {col}:"
    )

    print(
        (products[col] == 0).sum()
    )


# ==========================================
# 84A. INSPECT ZERO-WEIGHT PRODUCTS
# ==========================================

zero_weight_products = products[
    products["product_weight_g"] == 0
]

print("\nProducts With Zero Weight:")
print(
    zero_weight_products[
        [
            "product_id",
            "product_category_name",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ]
)


# ==========================================
# 84B. FIX ZERO PRODUCT WEIGHTS
# ==========================================

zero_weight = products["product_weight_g"] <= 0

print("\nZero/Invalid Weights Before Fix:")
print(zero_weight.sum())

# Temporarily convert zero weight to missing
products.loc[
    zero_weight,
    "product_weight_g"
] = np.nan

# Fill using category median
products["product_weight_g"] = (
    products.groupby("product_category_name")[
        "product_weight_g"
    ]
    .transform(
        lambda x: x.fillna(x.median())
    )
)

print("\nZero/Invalid Weights After Category Imputation:")
print(
    (products["product_weight_g"] <= 0).sum()
)

# ==========================================
# 84C. VERIFY WEIGHT IMPUTATION
# ==========================================

print("\nCorrected Zero-Weight Products:")

print(
    products.loc[
        zero_weight,
        [
            "product_id",
            "product_category_name",
            "product_weight_g"
        ]
    ]
)

    # ==========================================
# 55. STANDARDIZE COLUMN NAMES
# ==========================================

products = products.rename(
    columns={
        "product_name_lenght": "product_name_length",
        "product_description_lenght": "product_description_length"
    }
)

# ==========================================
# 56. CREATE PRODUCT VOLUME
# ==========================================

products["product_volume_cm3"] = (
    products["product_length_cm"]
    * products["product_height_cm"]
    * products["product_width_cm"]
)


# ==========================================
# 57. CREATE DIMENSIONAL WEIGHT
# ==========================================

products["dimensional_weight_g"] = (
    products["product_volume_cm3"]
    / 5
)

# ==========================================
# 58. CREATE PRODUCT SIZE CATEGORY
# ==========================================

products["product_size_category"] = np.select(
    [
        products["product_volume_cm3"] < 1000,
        products["product_volume_cm3"].between(1000, 5000),
        products["product_volume_cm3"].between(5000, 20000),
        products["product_volume_cm3"] > 20000
    ],
    [
        "Small",
        "Medium",
        "Large",
        "Extra Large"
    ],
    default="Unknown"
)

# ==========================================
# 85. FINAL ZERO-DIMENSION CHECK
# ==========================================

for col in dimension_columns:
    print(
        f"\nZero values in {col}:"
    )

    print(
        (products[col] == 0).sum()
    )

    # ==========================================
# 53. CHECK INVALID PRODUCT DIMENSIONS
# ==========================================

for col in dimension_columns:
    print(
        f"\nNegative values in {col}:"
    )

    print(
        (products[col] < 0).sum()
    )


    # ==========================================
# 59. FINAL PRODUCTS DATA QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL PRODUCTS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(products.shape)

print("\nFinal Columns:")
print(products.columns.tolist())

print("\nFinal Missing Values:")
print(products.isnull().sum())

print("\nDuplicate Product IDs:")
print(
    products["product_id"].duplicated().sum()
)

print("\nZero Product Weights:")
print(
    (products["product_weight_g"] == 0).sum()
)

print("\nNegative Product Weights:")
print(
    (products["product_weight_g"] < 0).sum()
)

print("\nProduct Size Distribution:")
print(
    products["product_size_category"].value_counts()
)

print("\nTop Product Categories:")
print(
    products["product_category_name"]
    .value_counts()
    .head(10)
)

print("\nCleaned Products Preview:")
print(products.head())


# ==========================================
# 60. SAVE CLEANED PRODUCTS
# ==========================================

products_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_products.csv"
)

products.to_csv(
    products_output_file,
    index=False
)

print("\n==========================================")
print("PRODUCTS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned products saved to: {products_output_file}"
)


# ==========================================
# 61. LOAD SELLERS DATA
# ==========================================

sellers = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_sellers_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL SELLERS DATA")
print("==========================================")

print("\nSellers Shape:")
print(sellers.shape)

print("\nSellers Columns:")
print(sellers.columns.tolist())

print("\nSellers Data Types:")
print(sellers.dtypes)

print("\nMissing Values:")
print(sellers.isnull().sum())

print("\nDuplicate Rows:")
print(sellers.duplicated().sum())


# ==========================================
# 62. CHECK DUPLICATE SELLER IDs
# ==========================================

print("\nDuplicate Seller IDs:")
print(
    sellers["seller_id"].duplicated().sum()
)

# ==========================================
# 63. SELLER LOCATION ANALYSIS
# ==========================================

print("\nNumber of Seller Cities:")
print(
    sellers["seller_city"].nunique()
)

print("\nNumber of Seller States:")
print(
    sellers["seller_state"].nunique()
)

print("\nTop Seller States:")
print(
    sellers["seller_state"].value_counts().head(10)
)

# ==========================================
# 64. CLEAN SELLER LOCATION TEXT
# ==========================================

sellers["seller_city"] = (
    sellers["seller_city"]
    .astype(str)
    .str.strip()
    .str.lower()
)

sellers["seller_state"] = (
    sellers["seller_state"]
    .astype(str)
    .str.strip()
    .str.upper()
)

# ==========================================
# 65. VALIDATE SELLER ZIP CODES
# ==========================================

print("\nSeller ZIP Code Statistics:")
print(
    sellers["seller_zip_code_prefix"].describe()
)

print("\nZIP Codes Below 10000:")
print(
    (
        sellers["seller_zip_code_prefix"] < 10000
    ).sum()
)

print("\nZIP Codes Above 99999:")
print(
    (
        sellers["seller_zip_code_prefix"] > 99999
    ).sum()
)

# ==========================================
# 66. STANDARDIZE SELLER ZIP CODE
# ==========================================

sellers["seller_zip_code_prefix"] = (
    sellers["seller_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

# ==========================================
# 67. CREATE SELLER LOCATION
# ==========================================

sellers["seller_location"] = (
    sellers["seller_city"]
    + ", "
    + sellers["seller_state"]
)

# ==========================================
# 68. VALIDATE SELLER STATES
# ==========================================

print("\nSeller States:")

print(
    sellers["seller_state"]
    .value_counts()
)


# ==========================================
# 69. FINAL SELLERS DATA QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL SELLERS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(sellers.shape)

print("\nFinal Columns:")
print(sellers.columns.tolist())

print("\nFinal Missing Values:")
print(sellers.isnull().sum())

print("\nDuplicate Seller IDs:")
print(
    sellers["seller_id"].duplicated().sum()
)

print("\nDuplicate Rows:")
print(
    sellers.duplicated().sum()
)

print("\nNumber of Seller Cities:")
print(
    sellers["seller_city"].nunique()
)

print("\nNumber of Seller States:")
print(
    sellers["seller_state"].nunique()
)

print("\nCleaned Sellers Preview:")
print(sellers.head())


# ==========================================
# 70. SAVE CLEANED SELLERS
# ==========================================

sellers_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_sellers.csv"
)

sellers.to_csv(
    sellers_output_file,
    index=False
)

print("\n==========================================")
print("SELLERS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned sellers saved to: {sellers_output_file}"
)


# ==========================================
# 71. LOAD REVIEWS DATA
# ==========================================

reviews = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_order_reviews_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL REVIEWS DATA")
print("==========================================")

print("\nReviews Shape:")
print(reviews.shape)

print("\nReviews Columns:")
print(reviews.columns.tolist())

print("\nReviews Data Types:")
print(reviews.dtypes)

print("\nMissing Values:")
print(reviews.isnull().sum())

print("\nDuplicate Rows:")
print(reviews.duplicated().sum())


# ==========================================
# 72. HANDLE MISSING REVIEW TITLES
# ==========================================

reviews["review_comment_title"] = (
    reviews["review_comment_title"]
    .fillna("No Title")
    .astype(str)
    .str.strip()
)

print("\nMissing Review Titles After Cleaning:")
print(
    reviews["review_comment_title"].isnull().sum()
)

# ==========================================
# 73. HANDLE MISSING REVIEW COMMENTS
# ==========================================

reviews["review_comment_message"] = (
    reviews["review_comment_message"]
    .fillna("No Comment")
    .astype(str)
    .str.strip()
)

print("\nMissing Review Comments After Cleaning:")
print(
    reviews["review_comment_message"].isnull().sum()
)


# ==========================================
# 74. CONVERT REVIEW DATES
# ==========================================

reviews["review_creation_date"] = pd.to_datetime(
    reviews["review_creation_date"],
    errors="coerce"
)

reviews["review_answer_timestamp"] = pd.to_datetime(
    reviews["review_answer_timestamp"],
    errors="coerce"
)

print("\nReview Creation Date Type:")
print(
    reviews["review_creation_date"].dtype
)

print("\nReview Answer Timestamp Type:")
print(
    reviews["review_answer_timestamp"].dtype
)

# ==========================================
# 75. CHECK REVIEW DATE CONVERSION
# ==========================================

print("\nMissing Review Creation Dates:")
print(
    reviews["review_creation_date"].isnull().sum()
)

print("\nMissing Review Answer Timestamps:")
print(
    reviews["review_answer_timestamp"].isnull().sum()
)


# ==========================================
# 76. REVIEW SCORE ANALYSIS
# ==========================================

print("\nReview Score Statistics:")
print(
    reviews["review_score"].describe()
)

print("\nReview Score Distribution:")
print(
    reviews["review_score"].value_counts()
    .sort_index()
)

# ==========================================
# 77. CHECK INVALID REVIEW SCORES
# ==========================================

invalid_scores = (
    (reviews["review_score"] < 1)
    |
    (reviews["review_score"] > 5)
)

print("\nInvalid Review Scores:")
print(
    invalid_scores.sum()
)

# ==========================================
# 78. CREATE SATISFACTION CATEGORY
# ==========================================

reviews["satisfaction_category"] = np.select(
    [
        reviews["review_score"] <= 2,
        reviews["review_score"] == 3,
        reviews["review_score"] >= 4
    ],
    [
        "Dissatisfied",
        "Neutral",
        "Satisfied"
    ],
    default="Unknown"
)

# ==========================================
# 79. CREATE SATISFACTION FLAG
# ==========================================

reviews["satisfaction_flag"] = np.where(
    reviews["review_score"] >= 4,
    1,
    0
)


# ==========================================
# 80. CALCULATE REVIEW RESPONSE TIME
# ==========================================

reviews["response_time_hours"] = (
    (
        reviews["review_answer_timestamp"]
        - reviews["review_creation_date"]
    )
    .dt.total_seconds()
    / 3600
)


# ==========================================
# 81. REVIEW RESPONSE TIME ANALYSIS
# ==========================================

print("\nResponse Time Statistics:")
print(
    reviews["response_time_hours"].describe()
)

print("\nNegative Response Times:")
print(
    (reviews["response_time_hours"] < 0).sum()
)


# ==========================================
# 82. CREATE REVIEW TIME FEATURES
# ==========================================

reviews["review_year"] = (
    reviews["review_creation_date"].dt.year
)

reviews["review_month"] = (
    reviews["review_creation_date"].dt.month
)

reviews["review_month_name"] = (
    reviews["review_creation_date"].dt.month_name()
)


# ==========================================
# 83. CREATE COMMENT AVAILABILITY FLAG
# ==========================================

reviews["has_comment"] = np.where(
    reviews["review_comment_message"] == "No Comment",
    0,
    1
)

print("\nComment Availability:")
print(
    reviews["has_comment"].value_counts()
)


# ==========================================
# 84. FINAL REVIEWS DATA QUALITY CHECK
# ==========================================

print("\n==========================================")
print("FINAL REVIEWS DATA QUALITY CHECK")
print("==========================================")

print("\nFinal Shape:")
print(reviews.shape)

print("\nFinal Columns:")
print(reviews.columns.tolist())

print("\nFinal Missing Values:")
print(reviews.isnull().sum())

print("\nDuplicate Review IDs:")
print(
    reviews["review_id"].duplicated().sum()
)

print("\nInvalid Review Scores:")
print(
    (
        (reviews["review_score"] < 1)
        |
        (reviews["review_score"] > 5)
    ).sum()
)

print("\nSatisfaction Categories:")
print(
    reviews["satisfaction_category"].value_counts()
)

print("\nComment Availability:")
print(
    reviews["has_comment"].value_counts()
)

print("\nCleaned Reviews Preview:")
print(reviews.head())



# ==========================================
# 85. SAVE CLEANED REVIEWS
# ==========================================

reviews_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_reviews.csv"
)

reviews.to_csv(
    reviews_output_file,
    index=False
)

print("\n==========================================")
print("REVIEWS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned reviews saved to: {reviews_output_file}"
)


# ==========================================
# 86. INSPECT DUPLICATE REVIEW IDs
# ==========================================

duplicate_review_ids = reviews[
    reviews["review_id"].duplicated(keep=False)
].sort_values("review_id")

print("\nDuplicate Review ID Records:")
print(
    duplicate_review_ids[
        [
            "review_id",
            "order_id",
            "review_score",
            "review_comment_title",
            "review_creation_date",
            "review_answer_timestamp"
        ]
    ].head(30)
)

print("\nNumber of Rows With Duplicate Review IDs:")
print(
    duplicate_review_ids.shape[0]
)


# ==========================================
# 87. REVIEW ID DUPLICATE FREQUENCY
# ==========================================

review_id_counts = (
    reviews["review_id"]
    .value_counts()
)

print("\nReview ID Frequency Distribution:")
print(
    review_id_counts.value_counts()
)

print("\nReview IDs Appearing More Than Once:")
print(
    (review_id_counts > 1).sum()
)


# ==========================================
# 88. REMOVE DUPLICATE REVIEW IDs
# ==========================================

print("\nRows Before Review ID Deduplication:")
print(reviews.shape)

reviews = reviews.drop_duplicates(
    subset=["review_id"],
    keep="first"
).copy()

print("\nRows After Review ID Deduplication:")
print(reviews.shape)

print("\nDuplicate Review IDs After Cleaning:")
print(
    reviews["review_id"].duplicated().sum()
)

# ==========================================
# 89. VERIFY REVIEW DUPLICATES
# ==========================================

print("\nDuplicate Complete Rows After Cleaning:")
print(
    reviews.duplicated().sum()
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
# 90. FINAL REVIEW SCORE SUMMARY
# ==========================================

print("\nFinal Review Score Distribution:")

print(
    reviews["review_score"]
    .value_counts()
    .sort_index()
)

print("\nFinal Average Review Score:")

print(
    reviews["review_score"].mean()
)

# ==========================================
# 91. FINAL SATISFACTION SUMMARY
# ==========================================

print("\nFinal Satisfaction Distribution:")

print(
    reviews["satisfaction_category"]
    .value_counts()
)

print("\nFinal Satisfaction Percentage:")

print(
    reviews["satisfaction_category"]
    .value_counts(normalize=True)
    .mul(100)
    .round(2)
)


# ==========================================
# 92. FINAL REVIEWS VALIDATION
# ==========================================

print("\n==========================================")
print("FINAL REVIEWS VALIDATION")
print("==========================================")

print("\nFinal Shape:")
print(reviews.shape)

print("\nFinal Missing Values:")
print(reviews.isnull().sum())

print("\nDuplicate Rows:")
print(reviews.duplicated().sum())

print("\nDuplicate Review IDs:")
print(
    reviews["review_id"].duplicated().sum()
)

print("\nInvalid Review Scores:")
print(
    (
        (reviews["review_score"] < 1)
        |
        (reviews["review_score"] > 5)
    ).sum()
)

print("\nNegative Response Times:")
print(
    (reviews["response_time_hours"] < 0).sum()
)

# ==========================================
# 85. SAVE CLEANED REVIEWS
# ==========================================

reviews_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_reviews.csv"
)

reviews.to_csv(
    reviews_output_file,
    index=False
)

print("\n==========================================")
print("REVIEWS CLEANING SUCCESS")
print("==========================================")

print(
    f"Cleaned reviews saved to: {reviews_output_file}"
)


# ==========================================
# 93. LOAD GEOLOCATION DATA
# ==========================================

geolocation = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_geolocation_dataset.csv"
    )
)

print("\n==========================================")
print("INITIAL GEOLOCATION DATA")
print("==========================================")

print("\nGeolocation Shape:")
print(geolocation.shape)

print("\nGeolocation Columns:")
print(geolocation.columns.tolist())

print("\nGeolocation Data Types:")
print(geolocation.dtypes)

print("\nMissing Values:")
print(geolocation.isnull().sum())

print("\nDuplicate Rows:")
print(geolocation.duplicated().sum())


# ==========================================
# 94. REMOVE EXACT DUPLICATE GEOLOCATION ROWS
# ==========================================

print("\nRows Before Deduplication:")
print(geolocation.shape)

geolocation = geolocation.drop_duplicates().copy()

print("\nRows After Deduplication:")
print(geolocation.shape)

print("\nDuplicate Rows After Cleaning:")
print(geolocation.duplicated().sum())


geolocation.drop_duplicates(
    subset=["geolocation_zip_code_prefix"]
)

# ==========================================
# 95. CHECK GEOLOCATION ZIP PREFIXES
# ==========================================

print("\nUnique ZIP Code Prefixes:")

print(
    geolocation[
        "geolocation_zip_code_prefix"
    ].nunique()
)

print("\nTotal Geolocation Rows:")

print(
    len(geolocation)
)


# ==========================================
# 96. ZIP PREFIX FREQUENCY
# ==========================================

zip_frequency = (
    geolocation[
        "geolocation_zip_code_prefix"
    ]
    .value_counts()
)

print("\nZIP Prefix Frequency Statistics:")

print(
    zip_frequency.describe()
)

print("\nZIP Prefixes With Multiple Coordinates:")

print(
    (zip_frequency > 1).sum()
)


# ==========================================
# 97. STANDARDIZE GEOLOCATION ZIP PREFIX
# ==========================================

geolocation["geolocation_zip_code_prefix"] = (
    geolocation[
        "geolocation_zip_code_prefix"
    ]
    .astype(str)
    .str.zfill(5)
)


# ==========================================
# 98. CLEAN GEOLOCATION CITY
# ==========================================

geolocation["geolocation_city"] = (
    geolocation["geolocation_city"]
    .astype(str)
    .str.strip()
    .str.lower()
)


# ==========================================
# 99. CLEAN GEOLOCATION STATE
# ==========================================

geolocation["geolocation_state"] = (
    geolocation["geolocation_state"]
    .astype(str)
    .str.strip()
    .str.upper()
)

# ==========================================
# 100. VALIDATE LATITUDE
# ==========================================

invalid_latitude = (
    (geolocation["geolocation_lat"] < -90)
    |
    (geolocation["geolocation_lat"] > 90)
)

print("\nInvalid Latitude Values:")
print(
    invalid_latitude.sum()
)


# ==========================================
# 101. VALIDATE LONGITUDE
# ==========================================

invalid_longitude = (
    (geolocation["geolocation_lng"] < -180)
    |
    (geolocation["geolocation_lng"] > 180)
)

print("\nInvalid Longitude Values:")
print(
    invalid_longitude.sum()
)

# ==========================================
# 102. GEOLOCATION RANGE
# ==========================================

print("\nLatitude Range:")

print(
    geolocation["geolocation_lat"].min(),
    "to",
    geolocation["geolocation_lat"].max()
)

print("\nLongitude Range:")

print(
    geolocation["geolocation_lng"].min(),
    "to",
    geolocation["geolocation_lng"].max()
)


# ==========================================
# 103. GEOLOCATION STATE ANALYSIS
# ==========================================

print("\nNumber of Geolocation States:")

print(
    geolocation["geolocation_state"].nunique()
)

print("\nGeolocation State Distribution:")

print(
    geolocation["geolocation_state"]
    .value_counts()
)


# ==========================================
# 104. CREATE ZIP-LEVEL GEOLOCATION SUMMARY
# ==========================================

geolocation_summary = (
    geolocation
    .groupby("geolocation_zip_code_prefix")
    .agg(
        geolocation_lat=(
            "geolocation_lat",
            "mean"
        ),
        geolocation_lng=(
            "geolocation_lng",
            "mean"
        ),
        geolocation_city=(
            "geolocation_city",
            lambda x: x.mode().iloc[0]
        ),
        geolocation_state=(
            "geolocation_state",
            lambda x: x.mode().iloc[0]
        )
    )
    .reset_index()
)

print("\nZIP-Level Geolocation Summary Shape:")
print(
    geolocation_summary.shape
)

print("\nZIP-Level Geolocation Preview:")
print(
    geolocation_summary.head()
)


# ==========================================
# 105. VALIDATE GEOLOCATION SUMMARY
# ==========================================

print("\nMissing Values In Summary:")

print(
    geolocation_summary.isnull().sum()
)

print("\nDuplicate ZIP Prefixes In Summary:")

print(
    geolocation_summary[
        "geolocation_zip_code_prefix"
    ].duplicated().sum()
)


# ==========================================
# 106. SAVE CLEAN GEOLOCATION
# ==========================================

geolocation_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_geolocation.csv"
)

geolocation.to_csv(
    geolocation_output_file,
    index=False
)


# ==========================================
# 107. SAVE GEOLOCATION SUMMARY
# ==========================================

geolocation_summary_file = os.path.join(
    PROCESSED_PATH,
    "geolocation_zip_summary.csv"
)

geolocation_summary.to_csv(
    geolocation_summary_file,
    index=False
)

print("\n==========================================")
print("GEOLOCATION CLEANING SUCCESS")
print("==========================================")

print(
    f"Clean geolocation saved to: "
    f"{geolocation_output_file}"
)

print(
    f"ZIP summary saved to: "
    f"{geolocation_summary_file}"
)



# ==========================================
# 108. LOAD CATEGORY TRANSLATION
# ==========================================

category_translation = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "product_category_name_translation.csv"
    )
)

print("\n==========================================")
print("INITIAL CATEGORY TRANSLATION DATA")
print("==========================================")

print("\nTranslation Shape:")
print(category_translation.shape)

print("\nTranslation Columns:")
print(category_translation.columns.tolist())

print("\nTranslation Data Types:")
print(category_translation.dtypes)

print("\nMissing Values:")
print(category_translation.isnull().sum())

print("\nDuplicate Rows:")
print(category_translation.duplicated().sum())


# ==========================================
# 109. CLEAN CATEGORY TRANSLATION
# ==========================================

category_translation["product_category_name"] = (
    category_translation["product_category_name"]
    .astype(str)
    .str.strip()
    .str.lower()
)

category_translation["product_category_name_english"] = (
    category_translation["product_category_name_english"]
    .astype(str)
    .str.strip()
    .str.lower()
)

print("\nCleaned Category Translation Preview:")
print(category_translation.head(10))


# ==========================================
# 110. CHECK CATEGORY DUPLICATES
# ==========================================

print("\nDuplicate Portuguese Categories:")
print(
    category_translation[
        "product_category_name"
    ].duplicated().sum()
)

print("\nDuplicate English Categories:")
print(
    category_translation[
        "product_category_name_english"
    ].duplicated().sum()
)


# ==========================================
# 111. CHECK CATEGORY TRANSLATIONS
# ==========================================

print("\nMissing Portuguese Categories:")
print(
    category_translation[
        "product_category_name"
    ].isnull().sum()
)

print("\nMissing English Categories:")
print(
    category_translation[
        "product_category_name_english"
    ].isnull().sum()
)

# ==========================================
# 112. SAVE CATEGORY TRANSLATION
# ==========================================

translation_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_category_translation.csv"
)

category_translation.to_csv(
    translation_output_file,
    index=False
)

print("\nClean category translation saved to:")
print(translation_output_file)

# ==========================================
# 113. LOAD CLEAN PRODUCTS
# ==========================================

products_for_merge = pd.read_csv(
    os.path.join(
        PROCESSED_PATH,
        "clean_products.csv"
    )
)

print("\nProducts Loaded For Category Merge:")
print(
    products_for_merge.shape
)


# ==========================================
# 114. CHECK CATEGORY TRANSLATION COVERAGE
# ==========================================

product_categories = (
    products_for_merge[
        "product_category_name"
    ]
    .dropna()
    .astype(str)
    .str.strip()
    .str.lower()
    .unique()
)

translation_categories = (
    category_translation[
        "product_category_name"
    ]
    .unique()
)

untranslated_categories = set(
    product_categories
) - set(
    translation_categories
)

print("\nUnique Product Categories:")
print(
    len(product_categories)
)

print("\nCategories In Translation Table:")
print(
    len(translation_categories)
)

print("\nUntranslated Product Categories:")
print(
    len(untranslated_categories)
)

print("\nUntranslated Category Names:")
print(
    sorted(untranslated_categories)
)


# ==========================================
# 115. MERGE ENGLISH CATEGORY NAMES
# ==========================================

products_for_merge = products_for_merge.merge(
    category_translation,
    on="product_category_name",
    how="left"
)

print("\nProducts After Category Merge:")
print(
    products_for_merge.shape
)



# ==========================================
# 116. CREATE FINAL PRODUCT CATEGORY
# ==========================================

products_for_merge["product_category_name_english"] = (
    products_for_merge[
        "product_category_name_english"
    ]
    .fillna("Unknown Category")
)

print("\nMissing English Categories After Cleaning:")
print(
    products_for_merge[
        "product_category_name_english"
    ].isnull().sum()
)


# ==========================================
# 117. FINAL CATEGORY CHECK
# ==========================================

print("\nUnique English Product Categories:")
print(
    products_for_merge[
        "product_category_name_english"
    ].nunique()
)

print("\nTop Product Categories:")
print(
    products_for_merge[
        "product_category_name_english"
    ]
    .value_counts()
    .head(15)
)


# ==========================================
# 118. PRODUCTS WITH ENGLISH CATEGORIES
# ==========================================

print("\nProducts With English Categories:")

print(
    products_for_merge[
        [
            "product_id",
            "product_category_name",
            "product_category_name_english",
            "product_weight_g",
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].head(10)
)


# ==========================================
# 119. SAVE FINAL PRODUCTS DATASET
# ==========================================

products_output_file = os.path.join(
    PROCESSED_PATH,
    "clean_products.csv"
)

products_for_merge.to_csv(
    products_output_file,
    index=False
)

print("\n==========================================")
print("PRODUCT CATEGORY MERGE SUCCESS")
print("==========================================")

print(
    f"Final products saved to: "
    f"{products_output_file}"
)