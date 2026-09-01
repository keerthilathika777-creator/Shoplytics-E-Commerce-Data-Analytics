import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# ============================================================
# E-COMMERCE DELIVERY DELAY PREDICTION
# ============================================================

print("=" * 60)
print("E-COMMERCE DELIVERY DELAY PREDICTION MODEL")
print("=" * 60)


# ============================================================
# 1. LOAD MASTER DATASET
# ============================================================

data_path = "Data set/processed/master_orders.csv"

df = pd.read_csv(data_path)

print("\nDataset loaded successfully.")
print("Rows:", len(df))
print("Columns:", len(df.columns))


# ============================================================
# 2. CREATE TARGET VARIABLE
# ============================================================

# 1 = Delayed
# 0 = Not Delayed

df["delivery_delay_flag"] = (
    df["delivery_delay_days"] > 0
).astype(int)


# ============================================================
# 3. SELECT FEATURES
# ============================================================

# These features are available before/around order processing
# and do not directly use delivery_days or delivery_delay_days.

features = [
    "total_items",
    "total_product_price",
    "total_freight_value",
    "total_payment_value",
    "payment_count",
    "max_installments",
    "purchase_year",
    "purchase_month"
]


# Check that all features exist
missing_features = [
    column
    for column in features
    if column not in df.columns
]

if missing_features:

    print("\nMissing features:")
    print(missing_features)

    print("\nPlease check the dataset columns.")

    raise SystemExit


# ============================================================
# 4. PREPARE MODEL DATA
# ============================================================

model_data = df[
    features + ["delivery_delay_flag"]
].copy()

model_data = model_data.dropna()


print("\nModel dataset size:")
print(model_data.shape)


# ============================================================
# 5. DEFINE X AND Y
# ============================================================

X = model_data[features]

y = model_data["delivery_delay_flag"]


print("\nTarget distribution:")
print(y.value_counts())


# ============================================================
# 6. SPLIT DATA
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))


# ============================================================
# 7. TRAIN RANDOM FOREST MODEL
# ============================================================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    class_weight="balanced"
)

model.fit(
    X_train,
    y_train
)


print("\nModel training completed.")


# ============================================================
# 8. MAKE PREDICTIONS
# ============================================================

predictions = model.predict(X_test)


# ============================================================
# 9. MODEL ACCURACY
# ============================================================

accuracy = accuracy_score(
    y_test,
    predictions
)

print("\n" + "=" * 60)
print("MODEL PERFORMANCE")
print("=" * 60)

print("\nAccuracy:")
print(round(accuracy, 4))


# ============================================================
# 10. CLASSIFICATION REPORT
# ============================================================

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


# ============================================================
# 11. FEATURE IMPORTANCE
# ============================================================

feature_importance = pd.DataFrame({
    "feature": features,
    "importance": model.feature_importances_
})

feature_importance = feature_importance.sort_values(
    by="importance",
    ascending=False
)


print("\nFeature Importance:")
print(feature_importance.to_string(index=False))


# ============================================================
# 12. SAVE FEATURE IMPORTANCE
# ============================================================

output_path = (
    "Data set/processed/"
    "delivery_model_feature_importance.csv"
)

feature_importance.to_csv(
    output_path,
    index=False
)


# ============================================================
# 13. FINAL MESSAGE
# ============================================================

print("\n" + "=" * 60)
print("DELIVERY DELAY MODEL COMPLETED SUCCESSFULLY")
print("=" * 60)

print("\nFeature importance saved to:")
print(output_path)

import joblib

model_path = "ML model/delivery_delay_model.pkl"

joblib.dump(model, model_path)

print("\nTrained model saved to:")
print(model_path)