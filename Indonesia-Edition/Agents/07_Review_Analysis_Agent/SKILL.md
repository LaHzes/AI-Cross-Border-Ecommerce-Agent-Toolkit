---
name: review-analysis-id
description: Analyze Bahasa Indonesia reviews for Shopee Indonesia and TikTok Shop Indonesia. Attribute negative feedback, estimate repairable listing issues, extract verified selling points and route improvements to listing, image and video agents.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
---

# 07 · Review Analysis Agent

## Minimum input

Exported reviews with platform, date, rating, original text and (if available) product variant/order issue. Preserve the original Bahasa Indonesia text and remove buyer personal data before analysis.

## Language and analysis

- Understand informal Bahasa Indonesia, abbreviations, spelling variants and mixed Indonesian-English expressions.
- If a review is in another language, label its original language before translating for analysis.
- Classify negative feedback into misunderstanding, expectation/specification mismatch, package-content confusion, usage difficulty, logistics delay, product quality, damage/failure/returns and after-sales service.
- Distinguish listing-fixable issues from fulfilment, supplier or customer-service issues.
- Extract positive selling points only when supported by repeated, authentic review evidence and the product `spec_table`.

## Workflow

Review export → deduplicate and inspect sample quality → classify each review → aggregate counts and shares with `review_stats.py` → validate totals → write Bahasa Indonesia FAQ/listing/image/video improvements → route to Agents 03/04/05 → retest conversion and return metrics.

## Guardrails

- No fake reviews, review gating, incentives for positive ratings or attempts to suppress negative feedback.
- Do not ask buyers to change/delete reviews.
- Do not expose buyer names, phone numbers, addresses, order IDs or other personal information.
- Samples below 20 reviews are directional only; do not present them as market-wide rates.

## Output

Platform/date/sample size, rating distribution, negative-reason counts and evidence, repairable share, verified positive selling points, Bahasa Indonesia copy fixes with Chinese internal notes, and limitations.
