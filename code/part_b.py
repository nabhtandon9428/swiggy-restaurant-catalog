import sys
sys.path.insert(0, ".")


import os
import sys

# Add the main project folder to Python's search path
sys.path.insert(0, os.getcwd())

import pandas as pd
from helpers import load_csv, fmt

# 1. LOAD CLEANED TIER-1 DATASET
df = load_csv("data/restaurants_tier1_clean.csv")
print("Part B analysis started...")
print("Restaurants loaded:", len(df))

# 2. CUISINE-WISE PERFORMANCE TABLE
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

cuisine_table.to_csv(
    "outputs/part_b_cuisine_table.csv",
    index=False,
    float_format="%.4f"
)

# 3. PRICE-TIER-WISE PERFORMANCE TABLE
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

tier_table.to_csv(
    "outputs/part_b_tier_table.csv",
    index=False,
    float_format="%.4f"
)

# 4. CUISINE AND PRICE-TIER COMBINATION TABLE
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

cell_table.to_csv(
    "outputs/part_b_cell_table.csv",
    index=False,
    float_format="%.4f"
)

# 5. DISPLAY TABLES
print("\n--- CUISINE PERFORMANCE ---")
print(cuisine_table.to_string(index=False))

print("\n--- PRICE TIER PERFORMANCE ---")
print(tier_table.to_string(index=False))

print("\n--- CUISINE AND PRICE-TIER PERFORMANCE ---")
print(cell_table.to_string(index=False))

print("\nPart B tables generated successfully!")
