import sys
sys.path.insert(0, ".")


import os
import sys
sys.path.insert(0, os.getcwd())

import pandas as pd
from helpers import load_csv, welch_test

# Load cleaned Tier-1 dataset
df = load_csv("data/restaurants_tier1_clean.csv")

alpha = 0.05

# --------------------------------------------------
# TEST 1: Premium vs Mid
# Claim: Premium restaurants are where the volume is.
# H0: Premium mean orders >= Mid mean orders
# H1: Premium mean orders < Mid mean orders
# --------------------------------------------------

premium_orders = df.loc[
    df["price_tier"] == "Premium", "monthly_orders"
]

mid_orders = df.loc[
    df["price_tier"] == "Mid", "monthly_orders"
]

test1_mean_a, test1_mean_b, test1_t, test1_df, test1_p = (
    welch_test(premium_orders, mid_orders)
)

test1_reject = "yes" if test1_p < alpha else "no"

# --------------------------------------------------
# TEST 2: Pizza vs Mughlai
# Claim: Pizza and Mughlai are equally popular.
# H0: Pizza mean orders >= Mughlai mean orders
# H1: Pizza mean orders < Mughlai mean orders
# --------------------------------------------------

pizza_orders = df.loc[
    df["cuisine"] == "Pizza", "monthly_orders"
]

mughlai_orders = df.loc[
    df["cuisine"] == "Mughlai", "monthly_orders"
]

test2_mean_a, test2_mean_b, test2_t, test2_df, test2_p = (
    welch_test(pizza_orders, mughlai_orders)
)

test2_reject = "yes" if test2_p < alpha else "no"

# --------------------------------------------------
# DISPLAY RESULTS
# --------------------------------------------------

print("--- PART B.2: HYPOTHESIS TEST RESULTS ---")

print("\nTEST 1: Premium vs Mid")
print("Premium mean orders:", test1_mean_a)
print("Mid mean orders:", test1_mean_b)
print("t-statistic:", test1_t)
print("Degrees of freedom:", test1_df)
print("One-tailed p-value:", test1_p)
print("Reject H0:", test1_reject)

print("\nTEST 2: Pizza vs Mughlai")
print("Pizza mean orders:", test2_mean_a)
print("Mughlai mean orders:", test2_mean_b)
print("t-statistic:", test2_t)
print("Degrees of freedom:", test2_df)
print("One-tailed p-value:", test2_p)
print("Reject H0:", test2_reject)

print("\nSignificance level:", alpha)

print("\nPart B.2 tests completed successfully!")
