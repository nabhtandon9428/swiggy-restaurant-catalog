import sys
sys.path.insert(0, ".")

import os
import sys
sys.path.insert(0, os.getcwd())

import pandas as pd
from helpers import load_csv, welch_test, fmt

# Load cleaned Tier-1 dataset
df = load_csv("data/restaurants_tier1_clean.csv")

# Cuisine performance
cuisine_table = (
    df.groupby("cuisine")
    .agg(
        restaurants=("restaurant_id", "count"),
        total_orders=("monthly_orders", "sum"),
        mean_orders=("monthly_orders", "mean"),
        mean_rating=("rating", "mean")
    )
    .reset_index()
    .sort_values("total_orders", ascending=False)
)

# Price-tier performance
tier_table = (
    df.groupby("price_tier")
    .agg(
        restaurants=("restaurant_id", "count"),
        total_orders=("monthly_orders", "sum"),
        mean_orders=("monthly_orders", "mean")
    )
    .reset_index()
    .sort_values("mean_orders", ascending=False)
)

# Cuisine and price-tier combinations
df["cell"] = df["cuisine"] + " | " + df["price_tier"]

cell_table = (
    df.groupby("cell")
    .agg(
        restaurants=("restaurant_id", "count"),
        mean_orders=("monthly_orders", "mean")
    )
    .reset_index()
)

cell_table = cell_table[cell_table["restaurants"] >= 10]
cell_table = cell_table.sort_values("mean_orders", ascending=False)

# Test 1: Premium vs Mid
premium_orders = df.loc[df["price_tier"] == "Premium", "monthly_orders"]
mid_orders = df.loc[df["price_tier"] == "Mid", "monthly_orders"]
test1 = welch_test(premium_orders, mid_orders)
test1_reject = "yes" if test1[4] < 0.05 else "no"

# Test 2: Pizza vs Mughlai
pizza_orders = df.loc[df["cuisine"] == "Pizza", "monthly_orders"]
mughlai_orders = df.loc[df["cuisine"] == "Mughlai", "monthly_orders"]
test2 = welch_test(pizza_orders, mughlai_orders)
test2_reject = "yes" if test2[4] < 0.05 else "no"

# Build results list
results = [
    ("top_cuisine_by_total_orders", cuisine_table.iloc[0]["cuisine"]),
    ("top_cuisine_total_orders", int(cuisine_table.iloc[0]["total_orders"])),
    ("top_cuisine_by_mean_orders", cuisine_table.sort_values("mean_orders", ascending=False).iloc[0]["cuisine"]),
    ("top_cuisine_mean_orders", cuisine_table["mean_orders"].max()),
    ("top_price_tier_by_mean_orders", tier_table.iloc[0]["price_tier"]),
    ("mean_orders_Budget", tier_table.loc[tier_table["price_tier"] == "Budget", "mean_orders"].iloc[0]),
    ("mean_orders_Mid", tier_table.loc[tier_table["price_tier"] == "Mid", "mean_orders"].iloc[0]),
    ("mean_orders_Premium", tier_table.loc[tier_table["price_tier"] == "Premium", "mean_orders"].iloc[0]),
    ("mean_orders_Luxe", tier_table.loc[tier_table["price_tier"] == "Luxe", "mean_orders"].iloc[0]),
    ("cells_with_10_or_more", len(cell_table)),
    ("best_cell", cell_table.iloc[0]["cell"]),
    ("best_cell_mean_orders", cell_table.iloc[0]["mean_orders"]),
    ("test1_mean_a", test1[0]),
    ("test1_mean_b", test1[1]),
    ("test1_t", test1[2]),
    ("test1_df", test1[3]),
    ("test1_p_one_tail", test1[4]),
    ("test1_reject_h0", test1_reject),
    ("test2_mean_a", test2[0]),
    ("test2_mean_b", test2[1]),
    ("test2_t", test2[2]),
    ("test2_df", test2[3]),
    ("test2_p_one_tail", test2[4]),
    ("test2_reject_h0", test2_reject)
]

# Save outputs
os.makedirs("outputs", exist_ok=True)
with open("outputs/part_b_results.txt", "w") as f:
    for key, value in results:
        if "p_one_tail" in key and isinstance(value, float):
            f.write(f"{key} = {value:.15g}\n")
        else:
            f.write(f"{key} = {fmt(value)}\n")

print("Saved outputs/part_b_results.txt!")
for key, value in results:
    print(f"{key} = {fmt(value)}")
