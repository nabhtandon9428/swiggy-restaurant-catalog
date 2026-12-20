
# Part D.3 – Dashboard Chart Specification

## 1. Dashboard Purpose

The dashboard helps Swiggy's category team compare cuisine demand, evaluate investment priorities and understand the relationship between restaurant supply and average monthly orders.

All figures are from a synthetic academic dataset representing a single monthly snapshot. They must not be interpreted as actual Swiggy business performance.

---

## 2. Chart 1 – Average Monthly Orders by Cuisine

### Business question
Which cuisines have the highest average monthly orders per restaurant?

### Chart specification
- Chart type: Horizontal bar chart.
- Analytical rule: Comparison.
- X-axis: Mean monthly orders per restaurant, measured in orders.
- Y-axis: Cuisine.
- Sorting: Descending order of mean monthly orders.
- Zero baseline: Mandatory. The horizontal axis must start at zero because bar lengths encode magnitude.
- Lie factor: Keep the displayed axis proportional to the actual values. Do not truncate the axis or use a broken axis.

### Colour and accessibility
Use one consistent colour for all cuisine bars. If highlighting the recommended three cuisines, use a colour-blind-safe contrasting colour and explain the highlight in the legend. Do not use a rainbow palette.

### Data values

| Cuisine | Mean monthly orders |
|---|---:|
| Biryani | 590.3534 |
| North Indian | 508.3802 |
| Fast Food | 465.7677 |
| South Indian | 442.5410 |
| Chinese | 380.2979 |
| Mughlai | 332.2267 |
| Pizza | 332.1134 |
| Street Food | 282.4583 |
| Bakery | 242.1571 |
| Desserts | 219.3750 |
| Continental | 160.9846 |
| Healthy Bowls | 150.2679 |

Source: outputs/part_b_cuisine_table.csv.

---

## 3. Chart 2 – Investment Score by Cuisine

### Business question
Which cuisines rank highest under the base investment scoring formula?

### Chart specification
- Chart type: Horizontal bar chart.
- Analytical rule: Comparison.
- X-axis: Standardised investment score, dimensionless.
- Y-axis: Cuisine.
- Sorting: Descending order of investment score.
- Zero baseline: Include zero and show negative as well as positive scores.
- Lie factor: Use a linear axis with consistent scaling. Do not exaggerate the relatively small score differences by truncating the axis.

### Colour and accessibility
Use a colour-blind-safe diverging palette centred on zero. Positive and negative values must be visually distinguishable. Avoid rainbow gradients.

### Data values

| Cuisine | Investment score |
|---|---:|
| Biryani | 0.805022 |
| South Indian | 0.372979 |
| Mughlai | 0.232571 |
| Desserts | 0.206335 |
| Bakery | 0.163364 |
| North Indian | 0.091391 |
| Pizza | -0.161160 |
| Healthy Bowls | -0.244828 |
| Fast Food | -0.262800 |
| Street Food | -0.292788 |
| Chinese | -0.384204 |
| Continental | -0.525883 |

Source: outputs/part_c_scores.csv.

---

## 4. Chart 3 – Restaurant Supply versus Average Monthly Orders

### Business question
Is there an observable relationship between the number of restaurants in a cuisine and average monthly orders per restaurant?

### Chart specification
- Chart type: Scatter plot.
- Analytical rule: Relationship.
- X-axis: Number of restaurants in the cuisine, measured in restaurants.
- Y-axis: Mean monthly orders per restaurant, measured in orders.
- Each point: One cuisine.
- Zero baseline: Both axes should start at zero for clear interpretation.
- Lie factor: Use linear axes and preserve the relative positions of all observations. Do not use distorted scaling or a misleading trend line.

### Colour and accessibility
Use a consistent, colour-blind-safe point colour. If highlighting the three recommended cuisines, use a separate accessible marker shape as well as colour. Do not use a rainbow palette.

### Data values

| Cuisine | Restaurants | Mean monthly orders |
|---|---:|---:|
| North Indian | 192 | 508.3802 |
| Fast Food | 155 | 465.7677 |
| Chinese | 141 | 380.2979 |
| South Indian | 122 | 442.5410 |
| Biryani | 116 | 590.3534 |
| Pizza | 97 | 332.1134 |
| Desserts | 96 | 219.3750 |
| Mughlai | 75 | 332.2267 |
| Street Food | 72 | 282.4583 |
| Bakery | 70 | 242.1571 |
| Continental | 65 | 160.9846 |
| Healthy Bowls | 56 | 150.2679 |

Source: outputs/part_b_cuisine_table.csv.

A scatter plot can reveal association but cannot establish causation. The observed relationship may be affected by other factors, and the dataset contains only one synthetic monthly snapshot.

---

## 5. Dashboard Layout

Place the dashboard title and data limitation notice at the top.

The first row should contain Chart 1, showing average monthly orders by cuisine, and Chart 2, showing investment scores. Place Chart 3 below them across the full dashboard width.

The charts should use consistent cuisine labels and clearly display their measurement units.

### Dashboard filters

Provide two filters:
1. Cuisine – allows the reader to focus on selected cuisines.
2. Recommended status – allows comparison of the three base recommendations against other cuisines.

The cuisine filter should update all three charts. The recommended-status filter should also update all three charts.

Chart 1 should be the primary entry point for understanding demand. Chart 2 should support investment prioritisation. Chart 3 should provide additional context on restaurant supply and average orders.

The dashboard is a proposed design specification; it does not claim that an interactive dashboard has already been implemented.

---

## 6. Interpretation and Governance

The charts must distinguish total orders from average monthly orders per restaurant.

Investment scores are relative standardised scores, not predicted revenue, profit or future demand.

The third and fourth base investment scores differ by only 0.026236. The dashboard should make this narrow gap visible and avoid presenting the third-ranked cuisine as decisively superior to the fourth.

All chart interpretations must state that the data is synthetic and represents one monthly snapshot. Correlation does not imply causation.
