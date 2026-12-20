# Swiggy Restaurant Catalog — KPI Tree

## 1. North Star Metric

**North Star: Total monthly orders across Tier-1 restaurant listings**

- Metric: `total_monthly_orders`
- Current value: **480,255 monthly orders**
- Population: 1,257 restaurant listings across eight Tier-1 cities.
- Owning team: **Category Leadership Team (Category Lead)**

### North Star formula

Total monthly orders = Number of Tier-1 restaurant listings × Average monthly orders per restaurant

Using the Part A results:

- Tier-1 restaurant listings (`tier1_rows`) = 1,257
- Average monthly orders per restaurant (`mean_monthly_orders`) = 382.0644

Calculation:

`1,257 × 382.0644 = 480,254.9508`

Rounded to the nearest whole order:

**Total monthly orders = 480,255**

The small difference is due to the average monthly orders being displayed to four decimal places.

## 2. Influencing Metrics (Drivers)

| Influencing metric | Formula / source | Current value | How it moves the North Star | Owning team |
|---|---|---:|---|---|
| Tier-1 restaurant listings | `tier1_rows` | 1,257 | Adding relevant restaurant listings expands catalog supply and creates more opportunities to generate orders. | Catalog Acquisition Team |
| Average monthly orders per restaurant | `total_monthly_orders / tier1_rows` | 382.0644 | Higher average orders per restaurant increase total orders without requiring the same proportional increase in restaurant count. | Category Growth Team |
| Mean cleaned restaurant rating | `mean_rating_clean` | 4.0872 | Better customer ratings may support customer confidence and repeat ordering, helping sustain order demand. | Restaurant Quality Team |

## 3. Guardrail Metrics (Watchouts)

| Guardrail metric | Formula | Current value | How pushing the North Star could damage it | Owning team |
|---|---|---:|---|---|
| Mean cleaned restaurant rating | `mean_rating_clean` | 4.0872 | Rapidly onboarding restaurants to increase order opportunities may reduce average catalog quality if new listings have poor customer experiences. | Restaurant Quality Team |
| Chain restaurant share | `chain_restaurants / tier1_rows` = `245 / 1,257` | 19.49% | Focusing only on high-volume chain restaurants could reduce independent restaurant representation and catalog diversity. | Catalog Strategy Team |
| Blank-rating share | `blank_rating / rows_after_dedupe` = `109 / 1,620` | 6.73% | Expanding the catalog without ensuring complete restaurant information may increase listings with missing customer ratings and weaken decision-making confidence. | Data Quality Team |

**Note:** Blank-rating share uses all 1,620 deduplicated rows across all cities, rather than only the 1,257 Tier-1 rows.

## 4. KPI Ownership and Accountability

Each metric has one accountable owning team:

- **Category Leadership Team (Category Lead):** Accountable for the North Star metric and overall category performance.
- **Catalog Acquisition Team:** Responsible for the number and relevance of Tier-1 restaurant listings.
- **Category Growth Team:** Responsible for improving average monthly orders per restaurant.
- **Restaurant Quality Team:** Responsible for monitoring and improving restaurant quality and customer ratings.
- **Catalog Strategy Team:** Responsible for maintaining a balanced mix of chain and independent restaurant listings.
- **Data Quality Team:** Responsible for completeness and reliability of restaurant catalog information.

## 5. Descriptive vs. Prescriptive Scope

This KPI tree is **descriptive** because it explains the current state of monthly orders, restaurant supply, average order volume and catalog quality using the available synthetic monthly snapshot.

It does not predict future orders or prove that any individual metric causes an increase in orders. Part C adds a **prescriptive decision perspective** by ranking cuisines for potential catalog investment using demand per restaurant, customer ratings and existing restaurant concentration.
