
# Part C – Cuisine Investment Recommendation

## 1. Recommendation to the Category Lead

Based on the base investment scoring model, the three recommended cuisines for investment are Biryani, South Indian and Mughlai.

The model gives the highest importance to average monthly orders (50%), followed by average customer rating (30%), while penalising cuisines with a larger existing restaurant count (20%).

### Recommended cuisines

| Rank | Cuisine | Mean monthly orders | Mean rating | Restaurants | Investment score |
|---|---|---:|---:|---:|---:|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.805022 |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.372979 |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.232571 |

**Biryani** is the strongest investment candidate. It has the highest average monthly orders among the 12 cuisines and the highest base investment score.

**South Indian** ranks second, supported by strong average monthly orders and a customer rating above 4.18.

**Mughlai** ranks third. Its relatively smaller restaurant base and good customer rating support its investment score.

## 2. Stability of Recommendations

The top-three cuisines change when the importance assigned to demand, quality and restaurant headroom is changed.

| Scoring method | Top three cuisines |
|---|---|
| Base | Biryani; South Indian; Mughlai |
| Demand-focused | Biryani; North Indian; South Indian |
| Quality-focused | Desserts; Bakery; Biryani |
| Headroom-focused | Biryani; Mughlai; Bakery |

Biryani is the only cuisine that appears in the top three under all four scoring methods. It is therefore the most stable recommendation.

South Indian is not stable across all scenarios. It appears in the base and demand-focused top three, but not in the quality-focused or headroom-focused top three.

Mughlai is also not stable across all scenarios. It appears in the base and headroom-focused top three, but not in the demand-focused or quality-focused top three.

**Business implication:** Biryani should be the first-priority investment candidate. South Indian can be prioritised when demand growth is the main objective. Mughlai can be considered when the business wants to explore a smaller existing restaurant base. The second and third recommendations should therefore be treated as conditional rather than equally robust choices.

## 3. Gap Between Third and Fourth Positions

Mughlai, ranked third, has an investment score of 0.232571.

Desserts, ranked fourth, has an investment score of 0.206335.

The difference is:

0.232571 - 0.206335 = 0.026236

The gap is relatively narrow. This indicates that Mughlai does not have a substantial scoring advantage over Desserts.

The category lead should therefore consider Desserts as a potential alternative, particularly if customer quality and ratings are given greater importance. Desserts has a mean rating of 4.5202, the highest among the 12 cuisines, although its mean monthly orders are lower at 219.3750.

## 4. Limitations and Interpretation

The investment score is a decision-support measure based on the selected indicators and weights. It should not be interpreted as proof that investing in a cuisine will cause higher orders or profits.

The analysis identifies correlations between cuisine-level restaurant counts, average orders and ratings. However, correlation does not imply causation. These relationships do not prove that increasing investment in a cuisine will cause higher orders or profits. Other factors, such as city-level demand, restaurant location, visibility, pricing, competition and delivery performance, may also influence results.

The dataset represents a single monthly snapshot of restaurant listings and orders. It does not establish whether these patterns remain stable over time or capture seasonality and longer-term changes in customer demand.

The analysis is based on a synthetic dataset created for this academic project and does not represent actual Swiggy business performance.

## 5. Final Conclusion

Biryani is the strongest and most stable investment recommendation across all four scoring methods. South Indian and Mughlai are the next two choices under the base model, but their rankings depend more heavily on the selected business priorities.

The category lead should prioritise Biryani for further evaluation and consider South Indian, Mughlai and Desserts as conditional opportunities. Before making actual investment decisions, the findings should be validated using longer-term, city-level and operational data.
