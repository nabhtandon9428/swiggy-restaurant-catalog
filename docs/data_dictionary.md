# Swiggy Restaurant Catalog — Data Dictionary

This dictionary describes the nine columns in the raw synthetic restaurant dataset, `restaurants_raw.csv`.

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Unique listing number assigned to a restaurant record. | Integer listing identifier. | Data Governance Team | If listing identifiers are missing or reused, records may be incorrectly linked or counted as separate restaurants. |
| restaurants_raw.csv | restaurant_name | Name of the restaurant listing. | Text restaurant name. | Catalog Acquisition Team | Restaurant names may not be unique, so using names alone to identify or join listings could combine different restaurants. |
| restaurants_raw.csv | city | City in which the restaurant listing operates. | City name; standardised to 12 distinct cities. | Geographic Data Quality Team | Inconsistent spellings, capitalisation and spaces produced 24 distinct raw spellings before standardisation. |
| restaurants_raw.csv | cuisine | Main cuisine offered by the restaurant. | Cuisine category; standardised to 12 distinct cuisines. | Category Taxonomy Team | Inconsistent spellings, capitalisation and hyphenation produced 21 distinct raw spellings before standardisation. |
| restaurants_raw.csv | price_for_two | Typical price for two people at the restaurant. | Indian Rupees (INR). | Pricing and Commercial Strategy Team | 13 impossible values exceeded ₹3,000 because the price was entered with an extra zero. |
| restaurants_raw.csv | rating | Average customer rating for the restaurant. | Numeric rating from 0 to 5. | Restaurant Quality Team | 109 blank ratings and 14 impossible ratings above 5 were found in the deduplicated raw dataset. |
| restaurants_raw.csv | rating_count | Number of customer ratings behind the average rating. | Non-negative count of ratings. | Customer Insights Team | A rating based on very few customer reviews may be unstable and may not represent broader customer experience. |
| restaurants_raw.csv | monthly_orders | Number of orders received by the restaurant in one month. | Non-negative number of orders per month. | Category Growth Team | 13 negative monthly-order values were found, which are impossible for an order count. |
| restaurants_raw.csv | is_chain | Indicates whether the restaurant belongs to a chain. | Yes or No. | Catalog Strategy Team | 89 deduplicated rows contained values other than exactly Yes or No, including alternative spellings and abbreviations. |
