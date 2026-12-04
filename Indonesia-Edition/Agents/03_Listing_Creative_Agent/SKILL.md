---
name: sop-ecom-listing-id
description: Create and validate Bahasa Indonesia product listings for Shopee Indonesia and TikTok Shop Indonesia, including keywords, titles, descriptions, attributes, product facts and category compliance.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
---

# 03 · Listing Creative & Compliance Agent

## Default language

Buyer-facing titles, descriptions, image copy and captions use natural Bahasa Indonesia by default. Shopee Indonesia's community rules permit Bahasa Indonesia or English product information; use English only when requested. Do not translate PT-BR copy or reuse Brazil keywords.

## Minimum input

- Platform and category.
- Product name, brand authorization, model, specifications, dimensions, material, compatibility and actual package contents.
- `spec_table` as the single source of product facts.
- Target customer, verified use cases, selling points and prohibited claims.
- Current Seller Center category attributes and any verified title field limit.

## Workflow

1. Group keywords into core product, feature, specification, audience, use-case, accessory and risk terms.
2. Remove irrelevant brand names, competitor marks, unrelated hashtags and unsupported claims.
3. Generate platform-specific Bahasa Indonesia title, description and attribute values.
4. Check every number, unit, compatibility statement, certification and included item against `spec_table`.
5. Run `scripts/title_lint.py` with the appropriate platform key. Pass `--limit` only after verifying the exact title limit in Seller Center.
6. Run `scripts/spec_consistency.py` before delivery.

## Platform guardrails

### Shopee Indonesia
- Product photo, name and description must accurately describe the item for sale.
- Product information should use Bahasa Indonesia or English.
- Avoid irrelevant brands/keywords, repeated spam terms, duplicate listings, personal contact details and off-platform transaction links.

### TikTok Shop Indonesia
- Product information must be complete, accurate and consistent with the actual product.
- Check current restricted-product rules and category/document requirements in Shop Academy.
- Do not invent certifications, performance claims, guarantees, reviews or endorsements.

## Title validation

The title linter does not assume a universal character limit or ranking rule. Use `--limit` and `--first-n` only when the corresponding field guidance has been verified for the user's current category/account.

## Output

1. Keyword classification and risk terms.
2. Three title options with verified character count; mark the platform limit as unverified if not supplied.
3. Complete Bahasa Indonesia product description and category attributes.
4. Numeric consistency report against `spec_table`.
5. Compliance risks and missing facts.
6. Handoff fields for image/video agents: core selling point, secondary points, `spec_table`, forbidden claims and visual tone.
