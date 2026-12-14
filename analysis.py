
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load the dataset
df = pd.read_csv("task1_marketplace_delivery_sla_raw.csv")

print("Original Dataset:")
print(df)

# 2. Convert date columns into datetime format
date_columns = [
    "order_date",
    "shipped_at",
    "delivered_at",
    "updated_at"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        format="%d-%m-%y",
        errors="coerce"
    )

# 3. Remove duplicate records
df = df.drop_duplicates()

# Keep the latest updated record for each order
df = df.sort_values("updated_at")
df = df.drop_duplicates(
    subset="order_id",
    keep="last"
)

# 4. Standardize courier names
df["courier"] = df["courier"].str.strip()

df["courier"] = df["courier"].replace({
    "shipquick": "ShipQuick",
    "Shipquick": "ShipQuick",
    "Fastbee": "FastBee",
    "fastbee": "FastBee",
    "Bluedart": "Blue Dart",
    "Blue dart": "Blue Dart"
})

# 5. Filter May 2026 delivered orders
df["order_status"] = (
    df["order_status"].str.strip().str.lower()
)

df["is_test_order"] = (
    df["is_test_order"].astype(str).str.strip().str.lower()
)

may_orders = df[
    (df["delivered_at"] >= "2026-05-01") &
    (df["delivered_at"] < "2026-06-01") &
    (df["order_status"] == "delivered") &
    (df["is_test_order"].isin(["no", "false", "0"]))
].copy()

# 6. Calculate actual transit days
may_orders["actual_transit_days"] = (
    may_orders["delivered_at"] -
    may_orders["shipped_at"]
).dt.days

# 7. Remove invalid records
eligible = may_orders[
    may_orders["shipped_at"].notna() &
    may_orders["promised_days"].notna() &
    (may_orders["promised_days"] >= 0) &
    (may_orders["actual_transit_days"] >= 0)
].copy()

# 8. Identify On Time and Late deliveries
eligible["delivery_status"] = (
    eligible["actual_transit_days"] <=
    eligible["promised_days"]
).map({
    True: "On Time",
    False: "Late"
})

# 9. Create courier-level summary
summary = eligible.groupby("courier").agg(
    eligible_orders=("order_id", "nunique"),
    on_time_orders=(
        "delivery_status",
        lambda x: (x == "On Time").sum()
    )
).reset_index()

# 10. Calculate on-time rate
summary["on_time_rate"] = (
    summary["on_time_orders"] /
    summary["eligible_orders"]
)

print("\nCourier Delivery Performance:")
print(summary.to_string(index=False))

# 11. Calculate overall performance
overall_rate = (
    eligible["delivery_status"].eq("On Time").sum()
    / len(eligible)
)

print("\nOverall On-Time Rate:", round(overall_rate * 100, 2), "%")

# 12. Visualization 1: On-time rate by courier
plt.figure(figsize=(8, 5))

plt.bar(
    summary["courier"],
    summary["on_time_rate"]
)

plt.title("On-Time Delivery Rate by Courier")
plt.xlabel("Courier")
plt.ylabel("On-Time Rate")
plt.ylim(0, 1.15)
plt.grid(axis="y")

for i, rate in enumerate(summary["on_time_rate"]):
    plt.text(i, rate + 0.03, f"{rate:.0%}", ha="center")

plt.tight_layout()
plt.savefig("chart1_on_time_rate.png")
plt.show()

# 13. Visualization 2: On-time vs Late orders
status_counts = eligible.groupby(
    ["courier", "delivery_status"]
).size().unstack(fill_value=0)

status_counts = status_counts.reindex(
    columns=["On Time", "Late"],
    fill_value=0
)

status_counts.plot(
    kind="bar",
    stacked=True,
    figsize=(8, 5)
)

plt.title("On-Time vs Late Orders by Courier")
plt.xlabel("Courier")
plt.ylabel("Number of Orders")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("chart2_delivery_status.png")
plt.show()

# 14. Save output files
summary.to_csv("courier_summary.csv", index=False)

eligible.to_csv("eligible_order_details.csv", index=False)

print("\nAnalysis completed successfully!")
print("Output files saved.")
