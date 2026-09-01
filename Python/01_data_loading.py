import pandas as pd
import os


# ============================================================
# E-COMMERCE ANALYTICS PROJECT
# DATA LOADING
# ============================================================

print("=" * 60)
print("E-COMMERCE DATA LOADING")
print("=" * 60)


# ============================================================
# 1. DEFINE DATA PATHS
# ============================================================

raw_path = "Data set/raw"


# ============================================================
# 2. DATASET FILES
# ============================================================

datasets = {
    "customers": "olist_customers_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "payments": "olist_order_payments_dataset.csv",
    "reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "geolocation": "olist_geolocation_dataset.csv",
    "category_translation": "product_category_name_translation.csv"
}


# ============================================================
# 3. LOAD DATASETS
# ============================================================

loaded_data = {}

for name, filename in datasets.items():

    file_path = os.path.join(raw_path, filename)

    if os.path.exists(file_path):

        loaded_data[name] = pd.read_csv(file_path)

        print(
            f"\n{name.upper()} loaded successfully"
        )

        print(
            f"Rows: {len(loaded_data[name])}"
        )

        print(
            f"Columns: {len(loaded_data[name].columns)}"
        )

    else:

        print(
            f"\nWARNING: File not found - {file_path}"
        )


# ============================================================
# 4. DISPLAY DATASET SUMMARY
# ============================================================

print("\n" + "=" * 60)
print("DATASET LOADING SUMMARY")
print("=" * 60)

for name, data in loaded_data.items():

    print(
        f"{name:<20} "
        f"{data.shape[0]:>8} rows | "
        f"{data.shape[1]:>3} columns"
    )


# ============================================================
# 5. DISPLAY SAMPLE DATA
# ============================================================

print("\n" + "=" * 60)
print("SAMPLE DATA")
print("=" * 60)

if "orders" in loaded_data:

    print("\nOrders Dataset:")
    print(loaded_data["orders"].head())


# ============================================================
# 6. FINAL MESSAGE
# ============================================================

print("\n" + "=" * 60)
print("DATA LOADING COMPLETED")
print("=" * 60)