import sys
sys.path.insert(0, ".")


import os
import pandas as pd

# Load the Part C.1 scores and Z-scores
df = pd.read_csv("outputs/part_c_scores.csv")

# Base scoring: 50% demand, 30% rating, minus 20% restaurant count
df["base_score"] = (
    0.50 * df["z_mean_orders"]
    + 0.30 * df["z_mean_rating"]
    - 0.20 * df["z_restaurants"]
)

# Define the three alternative weight combinations
weight_sets = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40)
}

# Get the top three cuisines under the base scoring method
base_ranked = df.sort_values(
    "base_score", ascending=False
).reset_index(drop=True)

base_top3 = base_ranked["cuisine"].head(3).tolist()

# Store top-three picks for each alternative
alternative_top3 = {}

for name, weights in weight_sets.items():

    w_orders, w_rating, w_restaurants = weights

    df[name + "_score"] = (
        w_orders * df["z_mean_orders"]
        + w_rating * df["z_mean_rating"]
        + w_restaurants * df["z_restaurants"]
    )

    ranked = df.sort_values(
        name + "_score", ascending=False
    )

    alternative_top3[name] = (
        ranked["cuisine"].head(3).tolist()
    )

# Find cuisines appearing in the top three in all four methods
stable_set = set(base_top3)

for picks in alternative_top3.values():
    stable_set = stable_set.intersection(set(picks))

# Preserve base-ranking order
stable_picks = [
    cuisine for cuisine in base_top3
    if cuisine in stable_set
]

# Prepare results in the exact order required by the brief
results = [
    ("pick_1", base_top3[0]),
    ("pick_2", base_top3[1]),
    ("pick_3", base_top3[2]),
    ("pick_1_score", f"{base_ranked.loc[0, 'base_score']:.6f}"),
    ("pick_2_score", f"{base_ranked.loc[1, 'base_score']:.6f}"),
    ("pick_3_score", f"{base_ranked.loc[2, 'base_score']:.6f}"),
    ("top3_demand", "; ".join(alternative_top3["demand"])),
    ("top3_quality", "; ".join(alternative_top3["quality"])),
    ("top3_headroom", "; ".join(alternative_top3["headroom"])),
    ("stable_in_all_four", "; ".join(stable_picks) if stable_picks else "none"),
    ("count_stable_in_all_four", str(len(stable_picks)))
]

# Save results
os.makedirs("outputs", exist_ok=True)

with open("outputs/part_c_results.txt", "w") as f:
    for key, value in results:
        f.write(f"{key} = {value}\n")

# Display results
print("--- PART C.2 STABILITY RESULTS ---")

for key, value in results:
    print(f"{key} = {value}")

print("\nAlternative scoring analysis completed successfully!")
