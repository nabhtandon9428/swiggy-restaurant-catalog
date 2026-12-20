
# Swiggy Restaurant Catalog — BITSoM Capstone Project

## 1. Project overview

This project analyses a synthetic Swiggy restaurant catalog to identify
restaurant supply, customer demand, cuisine performance and pricing
opportunities across Tier-1 Indian cities.

**Important:** The dataset is synthetic and generated specifically for
this academic project. It does not represent actual Swiggy operating data.

## 2. Dataset scope

- Raw dataset: 1,665 rows.
- Tier-1 cities: Mumbai, Delhi, Bengaluru, Hyderabad, Chennai, Kolkata,
  Pune and Ahmedabad.
- Tier-2 cities are included in the raw extract but excluded from the
  analytical population.
- The analysis covers 12 cuisines and four price tiers.

## 3. Data fingerprint

The following fingerprint was reproduced by running `generate_data.py`:

restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700

## 4. Part A — Data cleaning methodology

The cleaning rules below follow the order specified in the faculty brief.

1. **Duplicates:** Exact duplicate rows are removed while keeping the
   first occurrence because repeated copies would otherwise inflate
   restaurant counts and demand measures.

2. **Defect counts:** Blank ratings, impossible numeric values and
   distinct raw city and cuisine spellings are counted after
   deduplication and before replacements so that the original data
   quality can be measured accurately.

3. **Text standardisation:** City and cuisine names are stripped,
   lower-cased and mapped to consistent spellings so that spelling,
   case and spacing variations do not create separate categories.

4. **Chain standardisation:** Values `yes` and `y` are converted to 1,
   while all other values are converted to 0, as required by the
   faculty's pinned rule.

5. **Impossible numeric values:** Ratings above 5, prices above
   INR 3,000 and negative monthly orders are replaced with the median
   of valid values from the deduplicated dataset across all cities,
   because the median is less sensitive to extreme observations.

6. **Median calculation timing:** The valid rating, price and monthly
   order medians are calculated before any impossible values are
   replaced, ensuring that replacement values are not influenced by
   earlier replacements.

7. **Blank ratings:** Blank ratings are retained rather than deleting
   those restaurants because a missing rating does not make the
   restaurant itself invalid.

8. **Rating mean calculation:** The mean of the non-blank ratings is
   calculated after impossible ratings are corrected but before blank
   ratings are filled, so the imputed values do not influence their
   own replacement mean.

9. **Geographic scope:** Only the eight specified Tier-1 cities are
   retained because the project defines these cities as the analytical
   population; the four Tier-2 cities are excluded.

10. **Price tiers:** Restaurants are classified using cleaned
    price-for-two values: Budget below INR 300, Mid from INR 300 to
    INR 599, Premium from INR 600 to INR 999, and Luxe at INR 1,000
    or above, allowing consistent price-segment comparisons.

## 5. Part A — Verified results

| Metric | Result |
|---|---:|
| Raw rows | 1,665 |
| Duplicate rows removed | 45 |
| Rows after deduplication | 1,620 |
| Blank ratings | 109 |
| Impossible ratings | 14 |
| Impossible prices | 13 |
| Negative monthly orders | 13 |
| Distinct city spellings before cleaning | 24 |
| Distinct cuisine spellings before cleaning | 21 |
| Distinct cities after cleaning | 12 |
| Distinct cuisines after cleaning | 12 |
| Median valid rating | 4.1000 |
| Median valid price | 370.0000 |
| Median valid monthly orders | 278.0000 |
| Mean observed rating | 4.0911 |
| Tier-1 rows | 1,257 |
| Tier-2 rows excluded | 363 |
| Chain restaurants | 245 |
| Budget restaurants | 427 |
| Mid restaurants | 582 |
| Premium restaurants | 203 |
| Luxe restaurants | 45 |
| Total monthly orders | 480,255 |
| Mean monthly orders | 382.0644 |
| Mean cleaned rating | 4.0872 |

## 6. Running the project

Python 3.9 or newer is required.

Run all commands from the project root directory.

### 6.1 Install dependencies

```bash
pip install -r requirements.txt
```

### 6.2 Generate the synthetic dataset

```bash
python generate_data.py
```

### 6.3 Run Part A — Data preparation

```bash
python code/part_a.py
```

### 6.4 Run Part B — Descriptive and statistical analysis

```bash
python code/part_b.py
python code/part_b_tests.py
python code/part_b_results.py
```

### 6.5 Run Part C — Cuisine investment scoring and stability

```bash
python code/part_c.py
python code/part_c_stability.py
```

### 6.6 Part D — AI assistant governance and decision communication

Part D deliverables are documented in the agent/ and docs/
directories. They include the agent specification, grounding pack,
baseline and guided assistant runs, verification log, chart
specification and executive memo.

Generated data is stored in data/. Do not commit the generated
data/ directory to the public repository. The dataset can be
regenerated by running generate_data.py.

## 7. AI assistance disclosure

An AI assistant was used to help draft, explain and debug Python code,
structure project documentation and interpret analytical outputs.
All reported numerical results are generated and verified by running
the project code.

## 8. Project status

All four project parts have been completed.

- **Part A:** Data generation, cleaning, fingerprint verification,
  KPI tree and data dictionary.
- **Part B:** Cuisine, price-tier and cuisine-tier analysis,
  hypothesis tests and findings.
- **Part C:** Cuisine investment scoring, alternative weighting
  scenarios, stability analysis and recommendation.
- **Part D:** AI assistant specification, grounding pack, baseline
  and guided runs, human verification log, chart specification
  and executive memo.

The project uses a synthetic dataset and its findings should not
be interpreted as actual Swiggy business performance.
