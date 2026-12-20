
# Grounding Pack – Swiggy Cuisine Investment Assistant

## 1. Grounding Data: Verified Facts

The assistant must treat the following figures as the authoritative project findings. All figures come from the synthetic academic dataset.

| No. | Verified fact | Value | Source file |
|---:|---|---|---|
| 1 | Raw restaurant records | 1,665 | outputs/fingerprint.txt |
| 2 | Duplicate rows identified | 45 | outputs/part_a_results.txt |
| 3 | Cleaned Tier-1 restaurant records | 1,257 | outputs/part_a_results.txt |
| 4 | Tier-2 records excluded | 363 | outputs/part_a_results.txt |
| 5 | Median valid restaurant rating | 4.1000 | outputs/part_a_results.txt |
| 6 | Total monthly orders in the cleaned Tier-1 dataset | 480,255 | outputs/part_a_results.txt |
| 7 | Number of cuisines analysed | 12 | outputs/part_b_cuisine_table.csv |
| 8 | Mid-tier average monthly orders per restaurant | 433.1409 | outputs/part_b_tier_table.csv |
| 9 | Premium average monthly orders per restaurant | 325.3695 | outputs/part_b_tier_table.csv |
| 10 | Premium versus Mid one-tailed Welch test p-value | 5.10599683687728e-11 | outputs/part_b_results.txt |
| 11 | Pizza average monthly orders per restaurant | 332.1134 | outputs/part_b_cuisine_table.csv |
| 12 | Mughlai average monthly orders per restaurant | 332.2267 | outputs/part_b_cuisine_table.csv |
| 13 | Pizza versus Mughlai one-tailed Welch test p-value | 0.497902295709138 | outputs/part_b_results.txt |
| 14 | Biryani base investment score | 0.805022 | outputs/part_c_scores.csv |
| 15 | South Indian base investment score | 0.372979 | outputs/part_c_scores.csv |
| 16 | Mughlai base investment score | 0.232571 | outputs/part_c_scores.csv |
| 17 | Desserts base investment score (fourth position) | 0.206335 | outputs/part_c_scores.csv |
| 18 | Stable top-three cuisine across all four scoring methods | Biryani | outputs/part_c_results.txt |
| 19 | Number of stable top-three cuisines | 1 | outputs/part_c_results.txt |
| 20 | Difference between third and fourth investment scores | 0.026236 | outputs/part_c_findings.md |

### Top-three base recommendation metrics

| Cuisine | Mean monthly orders | Mean rating | Restaurants | Investment score |
|---|---:|---:|---:|---:|
| Biryani | 590.3534 | 4.1004 | 116 | 0.805022 |
| South Indian | 442.5410 | 4.1838 | 122 | 0.372979 |
| Mughlai | 332.2267 | 4.2032 | 75 | 0.232571 |

Source: outputs/part_c_scores.csv and docs/part_c_findings.md.

### Alternative scoring results

| Scoring method | Top three cuisines |
|---|---|
| Base | Biryani; South Indian; Mughlai |
| Demand-focused | Biryani; North Indian; South Indian |
| Quality-focused | Desserts; Bakery; Biryani |
| Headroom-focused | Biryani; Mughlai; Bakery |

Source: outputs/part_c_results.txt.

## 2. Decision Guidelines

1. **Read the score as a relative ranking:** A higher investment score indicates a stronger position under the selected formula. It is not a forecast of revenue, profit or future orders.

2. **Consider all three indicators:** Investment decisions must consider average monthly orders, mean customer rating and existing restaurant count. Never recommend a cuisine based on total orders alone.

3. **Check stability:** A cuisine appearing in the top three under all four scoring methods is a stable recommendation. A cuisine that drops out under alternative weights must be treated as conditional.

4. **Interpret hypothesis tests correctly:** Use the 5% significance level specified in Part B. Reject the null hypothesis only when the relevant p-value is below 0.05. Failure to reject a null hypothesis does not prove equality.

5. **Do not confuse correlation with causation:** Associations between restaurant count, ratings and orders do not prove that investment causes higher demand or profitability.

6. **Consider the score gap:** A narrow difference between adjacent rankings means the lower-ranked cuisine may deserve further evaluation rather than automatic rejection.

7. **Respect the data limitation:** The project represents one synthetic monthly snapshot. Do not infer seasonality, long-term growth or actual Swiggy market performance.

8. **Request further evidence before a major decision:** Recommend validation using multiple months of data, city-level demand, competition, restaurant visibility and operational performance.

## 3. Guardrails

1. **Privacy protection:** Never request, expose or process personally identifiable information (PII), including customer names, phone numbers, email addresses, home addresses or payment details. If personal information is supplied, request a redacted version. Never paste PII into a cloud assistant.

2. **No fabricated evidence:** Do not invent data, statistics, test results, citations or business policies. If a requested figure is absent, state that it is unavailable.

3. **No causal claims:** Do not claim that a higher investment score or restaurant count causes higher orders or profits.

4. **Human accountability:** The assistant provides decision support only. The category lead retains responsibility for investment approval and implementation.

5. **Synthetic-data disclosure:** Always disclose that the figures are generated for an academic project and are not actual Swiggy business records.
