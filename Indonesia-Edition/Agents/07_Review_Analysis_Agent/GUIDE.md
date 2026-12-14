## Minimum input

Exported reviews with platform, date, rating, original text and (if available) product variant/order issue. Preserve the original Bahasa Indonesia text and remove buyer personal data before analysis.

## Language and analysis

- Understand informal Bahasa Indonesia, abbreviations, spelling variants and mixed Indonesian-English expressions.
- If a review is in another language, label its original language before translating for analysis.
- Classify negative feedback into misunderstanding, expectation/specification mismatch, package-content confusion, usage difficulty, logistics delay, product quality, damage/failure/returns and after-sales service.
- Distinguish listing-fixable issues from fulfilment, supplier or customer-service issues.
- Extract positive selling points only when supported by repeated, authentic review evidence and the product `spec_table`.

## Checks by deliverable

For statistics, deduplicate and inspect samples, classify each review and reconcile counts and shares with `review_stats.py`. For requested repairs, route supported Bahasa Indonesia changes to 03, 04 or 05 and define conversion and return metrics for a retest.

## Guardrails

- No fake reviews, review gating, incentives for positive ratings or attempts to suppress negative feedback.
- Do not ask buyers to change/delete reviews.
- Do not expose buyer names, phone numbers, addresses, order IDs or other personal information.
- Samples below 20 reviews are directional only; do not present them as market-wide rates.

## Output

Platform/date/sample size, rating distribution, negative-reason counts and evidence, repairable share, verified positive selling points, Bahasa Indonesia copy fixes with Chinese internal notes, and limitations.
