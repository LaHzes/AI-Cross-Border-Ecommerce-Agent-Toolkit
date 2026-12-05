# TASK · Review Classification and Attribution · Indonesia

Classify authentic Shopee Indonesia or TikTok Shop Indonesia reviews. Preserve the original Bahasa Indonesia wording and do not infer facts that are not in the review or product data.

## Required input

- Platform and export date range.
- Rating and original review text.
- Product variant/order issue if available.
- `spec_table`, package contents and usage scope for product-related attribution.
- Buyer personal data must be removed before analysis.

## Eight attribution categories

| Category | What it means | Typical owner |
|---|---|---|
| Misunderstanding | Buyer misunderstood a product fact that may be missing or unclear in the listing | Listing/content |
| Specification expectation mismatch | Actual product/spec differs from buyer expectation or listing claim | Listing/product |
| Package/accessory misunderstanding | Buyer expected an item not included or the package list was unclear | Listing/packaging |
| Usage difficulty | Buyer does not understand operation, setup or care | Instructions/video |
| Slow shipping | Delivery delay or tracking issue | Fulfilment/logistics |
| Product quality | Product defect or unstable quality | Supplier/quality control |
| Damage/failure/return | Item arrived damaged, failed or was returned | Packaging/supplier/fulfilment |
| After-sales service | Response, repair, warranty or support issue | Customer service |

For each review, output one primary category and optional secondary tag. Do not force a category when evidence is insufficient; use `uncertain`.

## Language notes

Recognize colloquial Bahasa Indonesia, abbreviations and mixed Indonesian-English text. Example expressions include `barang sesuai`, `pengiriman lama`, `tidak termasuk`, `mudah dipakai`, `rusak`, `kurang jelas`, `tidak berfungsi`. These are examples, not fixed sentiment labels.

## Output

Review ID (anonymized), rating, short neutral summary, exact evidence phrase, primary category, repairable by listing/content (yes/no/uncertain), owner and confidence. Aggregate totals must match the number of reviews analyzed.

## Integrity

Do not fabricate reviews, infer review authenticity from tone alone, encourage rating changes or expose buyer personal information.
