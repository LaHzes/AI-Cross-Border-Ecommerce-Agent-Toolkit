# TASK · Indonesia Market Analysis

Use the normalized data and `market_metrics.py` report. Do not recalculate the metrics by hand.

## Analysis sequence

1. **Data quality:** platform, category, source/export date, sample size, field coverage, missing revenue and duplicates.
2. **Market capacity:** total monthly sales and revenue, average/median IDR price, price range and top-item concentration.
3. **Competition:** brand and seller CR3/CR10/HHI; note when CR10 is meaningless because there are ten or fewer entities.
4. **IDR price bands:** identify sales peaks and statistically meaningful valleys; compare each band with actual landed cost and fees.
5. **Configuration:** compare item count, total sales, average sales, share and top-item concentration for each configuration.
6. **Platform difference:** keep Shopee and TikTok Shop separate; explain observable differences only when exports are comparable.
7. **Indonesia risks:** category-specific permits, shipping, package dimensions, damage, returns and service capability.

## Output

### 1. Executive summary

State whether the evidence supports further product investigation. Distinguish data from judgment.

### 2. Data quality and sample limitations

| Item | Result |
|---|---|
| Platform / category | |
| Export date / source | |
| Sample size | |
| Missing revenue rows | |
| Estimated fields | |

### 3. Market capacity and competition

Summarize total sales/revenue and brand/seller concentration with source values.

### 4. IDR price bands and configuration opportunities

| Price band (Rp) | Items | Sales | Average sales/item | Revenue coverage | Interpretation |
|---|---:|---:|---:|---:|---|

### 5. Indonesia risks and next data needed

List category-specific checks without assuming every certification applies to every product.

### 6. Handoff to Agent 02

Provide candidate price band, candidate configuration, landed-cost ceiling to test, fee inputs still missing and unresolved risks.

## Guardrails

No invented GMV, growth rate, fee rate, category permit or market-share benchmark. If a number is absent from the script report, mark `[INPUT_MISSING]`.
