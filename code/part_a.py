
import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

os.makedirs("outputs", exist_ok=True)

# 1. Load raw data
df = load_csv("data/restaurants_raw.csv")
raw_rows = len(df)

# 2. Remove exact duplicates and count them
df = drop_exact_duplicates(df)
rows_after_dedupe = len(df)
duplicate_rows = raw_rows - rows_after_dedupe

# 3. Count defects before replacing anything
blank_rating = int(df["rating"].isna().sum())
impossible_rating = int((df["rating"] > 5).sum())
impossible_price = int((df["price_for_two"] > 3000).sum())
negative_orders = int((df["monthly_orders"] < 0).sum())

distinct_city_spellings_before = count_distinct(df["city"])
distinct_cuisine_spellings_before = count_distinct(df["cuisine"])

# Count invalid is_chain spellings for the data dictionary
invalid_is_chain = int((~df["is_chain"].isin(["Yes", "No"])).sum())

# 4. Standardise city names
def clean_city(value):
    value = str(value).strip().lower()

    synonyms = {
        "bangalore": "Bengaluru",
        "new delhi": "Delhi",
        "bombay": "Mumbai",
        "calcutta": "Kolkata",
        "madras": "Chennai"
    }

    return synonyms.get(value, value.title())


df["city"] = df["city"].map(clean_city)

# 5. Standardise cuisine names
def clean_cuisine(value):
    value = str(value).strip().lower()
    value = value.replace("-", " ")

    if value == "fastfood":
        value = "fast food"

    return value.title()


df["cuisine"] = df["cuisine"].map(clean_cuisine)

# 6. Standardise chain values
def clean_chain(value):
    value = str(value).strip().lower()
    return 1 if value in ["yes", "y"] else 0


df["is_chain"] = df["is_chain"].map(clean_chain)

distinct_city_after = count_distinct(df["city"])
distinct_cuisine_after = count_distinct(df["cuisine"])

# 7. Calculate medians using valid values before replacing anything
median_valid_rating = df.loc[df["rating"] <= 5, "rating"].median()
median_valid_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
median_valid_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()

# 8. Replace impossible values with the calculated medians
df.loc[df["rating"] > 5, "rating"] = median_valid_rating
df.loc[df["price_for_two"] > 3000, "price_for_two"] = median_valid_price
df.loc[df["monthly_orders"] < 0, "monthly_orders"] = median_valid_orders

# 9. Fill blank ratings with the mean after impossible-value replacement
mean_rating_observed = df["rating"].mean()
df["rating"] = df["rating"].fillna(mean_rating_observed)

# 10. Keep only Tier-1 cities
tier1_cities = [
    "Mumbai", "Delhi", "Bengaluru", "Hyderabad",
    "Chennai", "Kolkata", "Pune", "Ahmedabad"
]

tier1_df = df[df["city"].isin(tier1_cities)].copy()

tier1_rows = len(tier1_df)
tier2_rows_excluded = rows_after_dedupe - tier1_rows

# 11. Create price tiers
def assign_price_tier(price):
    if price < 300:
        return "Budget"
    elif price < 600:
        return "Mid"
    elif price < 1000:
        return "Premium"
    else:
        return "Luxe"


tier1_df["price_tier"] = tier1_df["price_for_two"].map(assign_price_tier)

# 12. Calculate final Tier-1 metrics
chain_restaurants = int(tier1_df["is_chain"].sum())

tier_Budget = int((tier1_df["price_tier"] == "Budget").sum())
tier_Mid = int((tier1_df["price_tier"] == "Mid").sum())
tier_Premium = int((tier1_df["price_tier"] == "Premium").sum())
tier_Luxe = int((tier1_df["price_tier"] == "Luxe").sum())

total_monthly_orders = tier1_df["monthly_orders"].sum()
mean_monthly_orders = tier1_df["monthly_orders"].mean()
mean_rating_clean = tier1_df["rating"].mean()

# 13. Write cleaned Tier-1 data for use in later parts
tier1_df.to_csv("data/restaurants_tier1_clean.csv", index=False)

# 14. Write results in the exact faculty-required order
results = [
    ("raw_rows", raw_rows),
    ("duplicate_rows", duplicate_rows),
    ("rows_after_dedupe", rows_after_dedupe),
    ("blank_rating", blank_rating),
    ("impossible_rating", impossible_rating),
    ("impossible_price", impossible_price),
    ("negative_orders", negative_orders),
    ("distinct_city_spellings_before", distinct_city_spellings_before),
    ("distinct_cuisine_spellings_before", distinct_cuisine_spellings_before),
    ("distinct_city_after", distinct_city_after),
    ("distinct_cuisine_after", distinct_cuisine_after),
    ("median_valid_rating", median_valid_rating),
    ("median_valid_price", median_valid_price),
    ("median_valid_orders", median_valid_orders),
    ("mean_rating_observed", mean_rating_observed),
    ("tier1_rows", tier1_rows),
    ("tier2_rows_excluded", tier2_rows_excluded),
    ("chain_restaurants", chain_restaurants),
    ("tier_Budget", tier_Budget),
    ("tier_Mid", tier_Mid),
    ("tier_Premium", tier_Premium),
    ("tier_Luxe", tier_Luxe),
    ("total_monthly_orders", total_monthly_orders),
    ("mean_monthly_orders", mean_monthly_orders),
    ("mean_rating_clean", mean_rating_clean)
]

with open("outputs/part_a_results.txt", "w") as f:
    for key, value in results:
        f.write(f"{key} = {fmt(value)}\n")

print("Part A cleaning completed successfully!")
print("Tier-1 cleaned rows:", tier1_rows)
print("Invalid is_chain spellings for data dictionary:", invalid_is_chain)
print("Results saved to outputs/part_a_results.txt")
print("Cleaned data saved to data/restaurants_tier1_clean.csv")
