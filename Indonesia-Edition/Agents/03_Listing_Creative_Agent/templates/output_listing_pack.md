# Listing Pack · Indonesia

**Product:** `<product_name>`
**Platform:** `shopee_id` / `tiktok_shop_id`
**Market:** Indonesia
**Buyer language:** Bahasa Indonesia
**Prompt version:** 03-Listing-Creative v0.5

## 1. Keyword groups

| Group | Keywords | Evidence/source | Usage |
|---|---|---|---|
| Core product | | | Title |
| Specification | | `spec_table` | Title/attributes |
| Audience | | | Title/description |
| Function | | | Title/description |
| Use case | | `usage_scope` | Description/image/video |
| Accessory | | Package contents | Description/image |
| Risk/excluded | | | Do not use |

## 2. Title options

| Option | Bahasa Indonesia title | Unicode character count | Main angle | Current verified field limit |
|---|---|---:|---|---|
| A | | | Specification-led | |
| B | | | Use-case-led | |
| C | | | Benefit-led | |

No title limit is assumed. Record the exact Seller Center limit and check date if supplied.

## 3. Product description

1. Short product introduction.
2. Verified core benefits.
3. Approved use cases.
4. Complete specification table.
5. Exact package contents and exclusions.
6. Confirmed warranty/service terms.
7. Care notes, compatibility limits and FAQs.

## 4. Selling-point hierarchy

| Level | Selling point | Evidence | Destination |
|---|---|---|---|
| One primary point | | | Main image/video hook/title |
| Secondary points | | | Detail images/description/video |
| Supporting facts | | | Specifications/FAQ |
| Claims to avoid | | | Block from all buyer-facing content |

## 5. Handoff fields

```yaml
market: Indonesia
platform: shopee_id # or tiktok_shop_id
buyer_language: Bahasa Indonesia
core_selling_point: ""
secondary_points: []
spec_table: {}
forbidden_words: []
keyword_classified: {}
title_final: ""
verified_title_limit: null
usage_scope_confirmed: []
package_contents: []
visual_tone_hint: ""
```

## 6. Fact and compliance checks

| Check | Result | Evidence / note |
|---|---|---|
| Title matches product | | |
| All numbers trace to `spec_table` | | |
| Brand use authorized | | |
| Package contents accurate | | |
| Usage scope accurate | | |
| Current platform fields checked | | |
| R1–R7 compliance scan | | |

## 7. Publish readiness

- [ ] Current Seller Center title/category fields checked.
- [ ] Product title, images and description match the actual item.
- [ ] No unsupported claims, fake proof or off-platform contact.
- [ ] All product facts and warranty terms verified.
- [ ] Downstream fields supplied to Agents 04 and 05.
