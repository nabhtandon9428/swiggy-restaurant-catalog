import sys
sys.path.insert(0, ".")


import os
import sys
sys.path.insert(0, os.getcwd())

import pandas as pd

# Load the cleaned Tier-1 dataset
df = pd.read_csv("data/restaurants_tier1_clean.csv")

# Calculate full-precision cuisine-level metrics
scores = (
    df.groupby("cuisine")
    .agg(
        restaurants=("restaurant_id", "count"),
        mean_orders=("monthly_orders", "mean"),
        mean_rating=("rating", "mean")
    )
    .reset_index()
)

# Calculate Z-scores using pandas default std()
scores["z_mean_orders"] = (
    scores["mean_orders"] - scores["mean_orders"].mean()
) / scores["mean_orders"].std()

scores["z_mean_rating"] = (
    scores["mean_rating"] - scores["mean_rating"].mean()
) / scores["mean_rating"].std()

scores["z_restaurants"] = (
    scores["restaurants"] - scores["restaurants"].mean()
) / scores["restaurants"].std()

# Apply the prescribed investment scoring formula
scores["score"] = (
    0.50 * scores["z_mean_orders"]
    + 0.30 * scores["z_mean_rating"]
    - 0.20 * scores["z_restaurants"]
)

# Sort cuisines by investment score
scores = scores.sort_values(
    "score", ascending=False
).reset_index(drop=True)

# Save exactly the five columns required by the brief
final_scores = scores[
    [
        "cuisine",
        "z_mean_orders",
        "z_mean_rating",
        "z_restaurants",
        "score"
    ]
]

os.makedirs("outputs", exist_ok=True)

final_scores.to_csv(
    "outputs/part_c_scores.csv",
    index=False,
    float_format="%.10f"
)

# Display ranking separately
print("--- PART C.1 INVESTMENT SCORES ---")
print(final_scores.to_string(index=False))

print("\nPart C.1 scoring completed successfully!")
print("Number of cuisines ranked:", len(final_scores))

print("\nTop three investment recommendations:")
print(
    scores[["cuisine", "mean_orders", "mean_rating",
            "restaurants", "score"]]
    .head(3)
    .to_string(index=False)
)
