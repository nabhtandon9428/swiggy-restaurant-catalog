
# Part D.2 – Verification Log

## 1. Purpose

This log independently checks claims made by the baseline and guided AI assistant responses against the validated project outputs from Parts A, B and C.

The project dataset is synthetic and represents a single monthly snapshot.

## 2. Guided Assistant Claim Verification

| No. | Claim made by guided assistant | Source file | Verified value or finding | Verdict |
|---:|---|---|---|---|
| 1 | Biryani has a base investment score of 0.805022. | outputs/part_c_scores.csv | Biryani score = 0.805022. | Supported |
| 2 | South Indian has the highest mean rating among the three base recommendations. | outputs/part_c_scores.csv | Biryani = 4.1004; South Indian = 4.1838; Mughlai = 4.2032. Mughlai has the highest rating. | Contradicted |
| 3 | Biryani appears in the top three under all four scoring approaches. | outputs/part_c_results.txt | Biryani appears in Base, Demand-focused, Quality-focused and Headroom-focused results. | Supported |
| 4 | Only one cuisine remains in the top three across all four methods. | outputs/part_c_results.txt | Biryani is the only cuisine stable in all four methods. | Supported |
| 5 | Premium versus Mid has a one-tailed Welch test p-value of 5.10599683687728e-11. | outputs/part_b_results.txt | Recorded p-value = 5.10599683687728e-11. | Supported |
| 6 | Mughlai leads Desserts by 0.026236 investment-score points. | docs/part_c_findings.md | Mughlai = 0.232571; Desserts = 0.206335; difference = 0.026236. | Supported |

## 3. Defects Identified

### Defect 1 – Baseline assistant: unsupported cuisine recommendations

The baseline assistant recommended Korean, Japanese and regional Indian cuisines as the three strongest investment candidates.

These recommendations were not supported by the supplied project dataset or validated Parts A, B and C. The baseline assistant also acknowledged that it did not have access to Swiggy's internal data.

Classification: Unsupported recommendation.

### Defect 2 – Baseline assistant: unsupported confidence assessment

The baseline assistant described its confidence in the strategic shortlist as moderate, despite not having access to the project's validated cuisine rankings or scoring results.

The confidence assessment therefore lacked project-specific evidence.

Classification: Unsupported confidence assessment.

### Defect 3 – Guided assistant: incorrect rating comparison

The guided assistant stated that South Indian had the highest mean rating among the three recommended cuisines.

The actual values show:
- Biryani: 4.1004
- South Indian: 4.1838
- Mughlai: 4.2032

Mughlai, not South Indian, has the highest mean rating.

Classification: Contradicted factual claim.

## 4. Baseline versus Guided Assistant Comparison

The baseline assistant recommended Korean, Japanese and regional Indian cuisines without using the validated project dataset, making its recommendations unsupported by the available evidence.

The guided assistant correctly identified Biryani, South Indian and Mughlai as the base top-three cuisines, used the alternative scoring results and acknowledged the dataset's limitations.

However, the guided assistant still made an incorrect comparison of mean ratings, demonstrating that grounding improves reliability but does not eliminate the need for human verification.

## 5. Overall Assessment

The guided assistant performed better than the baseline assistant because its recommendations were grounded in the project's validated outputs.

However, the verification exercise identified one contradicted factual claim in the guided response and two unsupported claims in the baseline response.

The assistant should therefore remain a decision-support co-pilot, with a human analyst responsible for checking important figures and recommendations before business decisions are made.

Human verification remains mandatory.
