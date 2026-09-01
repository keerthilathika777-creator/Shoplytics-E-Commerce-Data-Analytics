import pandas as pd

# ==========================================================
# FINAL E-COMMERCE ANALYSIS REPORT
# ==========================================================

print("\n" + "=" * 70)
print("FINAL E-COMMERCE BUSINESS ANALYSIS REPORT")
print("=" * 70)


# ==========================================================
# 1. LOAD DATA
# ==========================================================

master_orders = pd.read_csv(
    "Data set/processed/master_orders.csv"
)

clean_reviews = pd.read_csv(
    "Data set/processed/clean_reviews.csv"
)

products = pd.read_csv(
    "Data set/processed/clean_products.csv"
)

customers = pd.read_csv(
    "Data set/processed/clean_customers.csv"
)

order_items = pd.read_csv(
    "Data set/processed/clean_order_items.csv"
)

sellers = pd.read_csv(
    "Data set/processed/clean_sellers.csv"
)


# ==========================================================
# 2. EXECUTIVE SUMMARY
# ==========================================================

print("\n" + "=" * 70)
print("1. EXECUTIVE SUMMARY")
print("=" * 70)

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

delivered_orders = (
    master_orders["order_status"] == "delivered"
).sum()

delivery_rate = (
    delivered_orders / total_orders
) * 100

print(f"""
The analysis covers {total_orders:,} orders,
{total_customers:,} customers,
{total_products:,} products,
and {total_sellers:,} sellers.

Total recorded payment value is R$ {total_revenue:,.2f}.

The average order value is R$ {average_order_value:,.2f}.

The average customer review score is
{average_review_score:.2f} out of 5.

Approximately {delivery_rate:.2f}% of orders reached
delivered status.
""")


# ==========================================================
# 3. SALES INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("2. SALES INSIGHTS")
print("=" * 70)

monthly_sales = (
    master_orders
    .groupby(["purchase_year", "purchase_month"])
    ["total_payment_value"]
    .sum()
    .reset_index()
)

highest_sales_month = (
    monthly_sales
    .sort_values("total_payment_value", ascending=False)
    .iloc[0]
)

print("\nHighest Revenue Month:")

print(
    f"{int(highest_sales_month['purchase_year'])}-"
    f"{int(highest_sales_month['purchase_month']):02d}"
)

print(
    f"Revenue: R$ "
    f"{highest_sales_month['total_payment_value']:,.2f}"
)

print("\nSales Insight:")

print("""
Monthly sales analysis can be used to identify periods
of strong and weak demand. Peak periods should be used
for inventory planning, marketing campaigns, and seller
capacity management.
""")


# ==========================================================
# 4. PRODUCT & CATEGORY INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("3. PRODUCT & CATEGORY INSIGHTS")
print("=" * 70)

if "product_category_name_english" in products.columns:

    category_analysis = (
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
            items_sold=("order_item_id", "count"),
            revenue=("price", "sum")
        )
        .reset_index()
    )

    category_analysis = category_analysis.sort_values(
        "revenue",
        ascending=False
    )

    print("\nTop 10 Categories By Revenue:")

    print(
        category_analysis
        .head(10)
        .round(2)
    )

    top_category = category_analysis.iloc[0]

    print("\nBest Performing Category:")

    print(
        f"{top_category['product_category_name_english']}"
    )

    print(
        f"Revenue: R$ {top_category['revenue']:,.2f}"
    )


# ==========================================================
# 5. CUSTOMER INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("4. CUSTOMER INSIGHTS")
print("=" * 70)

if "customer_state" in customers.columns:

    state_analysis = (
        customers
        .groupby("customer_state")
        .size()
        .reset_index(name="customer_count")
        .sort_values(
            "customer_count",
            ascending=False
        )
    )

    print("\nTop 10 Customer States:")

    print(
        state_analysis
        .head(10)
    )

    top_state = state_analysis.iloc[0]

    print(
        f"\nLargest Customer Base: "
        f"{top_state['customer_state']}"
    )

    print(
        f"Customers: {int(top_state['customer_count']):,}"
    )


# ==========================================================
# 6. PAYMENT INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("5. PAYMENT INSIGHTS")
print("=" * 70)

payment_analysis = (
    master_orders
    .groupby("primary_payment_type")
    .agg(
        orders=("order_id", "count"),
        revenue=("total_payment_value", "sum")
    )
    .reset_index()
    .sort_values(
        "orders",
        ascending=False
    )
)

print("\nPayment Method Distribution:")

print(
    payment_analysis.round(2)
)

top_payment = payment_analysis.iloc[0]

print(
    f"\nMost Used Payment Method: "
    f"{top_payment['primary_payment_type']}"
)

print(
    f"Orders: {int(top_payment['orders']):,}"
)


# ==========================================================
# 7. DELIVERY INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("6. DELIVERY INSIGHTS")
print("=" * 70)

delivered_data = master_orders[
    master_orders["order_status"] == "delivered"
].copy()

average_delivery_days = (
    delivered_data["delivery_days"].mean()
)

median_delivery_days = (
    delivered_data["delivery_days"].median()
)

late_orders = (
    delivered_data["delivery_delay_days"] > 0
).sum()

late_percentage = (
    late_orders
    / len(delivered_data)
    * 100
)

print(
    f"\nAverage Delivery Time: "
    f"{average_delivery_days:.2f} days"
)

print(
    f"Median Delivery Time: "
    f"{median_delivery_days:.2f} days"
)

print(
    f"Late Delivered Orders: "
    f"{late_orders:,}"
)

print(
    f"Late Delivery Percentage: "
    f"{late_percentage:.2f}%"
)

print("""
Delivery performance is an important customer experience
factor. Late deliveries should be monitored by seller,
region, product category, and time period to identify
operational bottlenecks.
""")


# ==========================================================
# 8. CUSTOMER SATISFACTION INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("7. CUSTOMER SATISFACTION INSIGHTS")
print("=" * 70)

satisfaction_analysis = (
    clean_reviews
    .groupby("satisfaction_category")
    .agg(
        reviews=("review_id", "count"),
        average_score=("review_score", "mean")
    )
    .reset_index()
)

satisfaction_analysis["percentage"] = (
    satisfaction_analysis["reviews"]
    / satisfaction_analysis["reviews"].sum()
    * 100
)

print("\nCustomer Satisfaction:")

print(
    satisfaction_analysis.round(2)
)

positive_reviews = (
    clean_reviews["review_score"] >= 4
).sum()

negative_reviews = (
    clean_reviews["review_score"] <= 2
).sum()

print(
    f"\nPositive Reviews (4-5): "
    f"{positive_reviews:,}"
)

print(
    f"Negative Reviews (1-2): "
    f"{negative_reviews:,}"
)


# ==========================================================
# 9. REVIEW COMMENT INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("8. REVIEW COMMENT INSIGHTS")
print("=" * 70)

comment_count = (
    clean_reviews["has_comment"] == 1
).sum()

comment_percentage = (
    comment_count
    / len(clean_reviews)
    * 100
)

print(
    f"\nReviews Containing Comments: "
    f"{comment_count:,}"
)

print(
    f"Percentage With Comments: "
    f"{comment_percentage:.2f}%"
)


# ==========================================================
# 10. ORDER STATUS INSIGHTS
# ==========================================================

print("\n" + "=" * 70)
print("9. ORDER STATUS INSIGHTS")
print("=" * 70)

order_status = (
    master_orders["order_status"]
    .value_counts()
    .reset_index()
)

order_status.columns = [
    "order_status",
    "order_count"
]

order_status["percentage"] = (
    order_status["order_count"]
    / total_orders
    * 100
)

print("\nOrder Status Distribution:")

print(
    order_status.round(2)
)


# ==========================================================
# 11. DATA QUALITY FINDINGS
# ==========================================================

print("\n" + "=" * 70)
print("10. DATA QUALITY FINDINGS")
print("=" * 70)

print("""
The cleaned master dataset contains one unique row per order.

Duplicate order IDs were eliminated.

Duplicate review IDs were eliminated.

Payment records were aggregated to the order level.

Review information was aggregated to the order level.

Missing delivery dates were retained where the order had
not completed the delivery process.

Missing review metrics were retained for orders that had
no review.

These missing values represent business-process states
rather than automatically indicating invalid records.
""")


# ==========================================================
# 12. BUSINESS RECOMMENDATIONS
# ==========================================================

print("\n" + "=" * 70)
print("11. BUSINESS RECOMMENDATIONS")
print("=" * 70)

print("""
1. Improve delivery performance
   - Investigate late deliveries.
   - Monitor carrier and seller performance.
   - Focus on regions with consistently long delivery times.

2. Focus on high-performing product categories
   - Maintain sufficient inventory.
   - Use successful categories in promotional campaigns.
   - Identify opportunities for cross-selling.

3. Improve customer satisfaction
   - Analyze low-score reviews.
   - Identify recurring customer complaints.
   - Connect negative reviews with delivery and product issues.

4. Optimize payment experience
   - Maintain strong support for the most popular payment method.
   - Monitor alternative payment methods.
   - Investigate failed or incomplete payment transactions.

5. Use sales trends for planning
   - Prepare inventory before peak demand periods.
   - Adjust marketing campaigns based on seasonal demand.
   - Improve seller capacity during high-volume periods.

6. Monitor seller performance
   - Identify high-performing sellers.
   - Investigate sellers associated with delays or poor reviews.
   - Encourage consistent service quality.

7. Use geographic insights
   - Identify major customer markets.
   - Optimize logistics and inventory placement.
   - Develop region-specific marketing strategies.
""")


# ==========================================================
# 13. FINAL CONCLUSION
# ==========================================================

print("\n" + "=" * 70)
print("12. FINAL CONCLUSION")
print("=" * 70)

print(f"""
The analysis demonstrates a large and diverse e-commerce
marketplace with {total_orders:,} orders and
{total_customers:,} customers.

The business generated approximately
R$ {total_revenue:,.2f} in recorded payment value.

Customer reviews indicate an overall average score of
{average_review_score:.2f} out of 5.

Delivery performance remains an important operational
area because late deliveries can negatively affect
customer satisfaction.

Product categories, payment methods, geographic markets,
seller performance, and customer reviews provide valuable
areas for business decision-making.

The cleaned and integrated dataset provides a reliable
foundation for future dashboard development, predictive
analysis, customer segmentation, and business
performance monitoring.
""")


# ==========================================================
# REPORT COMPLETE
# ==========================================================

print("\n" + "=" * 70)
print("FINAL REPORT COMPLETED SUCCESSFULLY")
print("=" * 70)