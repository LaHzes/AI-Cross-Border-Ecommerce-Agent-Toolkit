---
name: sop-ecom-image-id
description: Product image planning and quality inspection for Shopee Indonesia and TikTok Shop Indonesia. Lock product identity, map a 1–9 image sequence to buyer questions, write Bahasa Indonesia image copy and create generation prompts.
metadata:
  version: 0.5.1
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
---

# 04 · Product Image Agent

## Core principle

Plan images to support the buyer's decision sequence, not to fill nine slots. The 1–9 image framework is a creative planning model, not a claim about either platform's current upload-slot limit.

## Product identity lock

Record the actual product type, shape, color, logo/text, materials, dimensions, ports/buttons, included accessories and features that must not change. Reuse these constraints in every image prompt to prevent product drift.

## Suggested image sequence

1. Main product identification.
2. One verified core selling point.
3. Problem/use-case explanation.
4. Material and construction details.
5. Specifications and dimensions.
6. Realistic use scene relevant to Indonesian buyers.
7. Variant/configuration comparison.
8. Exact package contents and exclusions.
9. Verified warranty/service/FAQ information where applicable.

Choose only the slots that answer real buyer questions. Do not invent certifications, performance, ratings, sales, guarantees or included accessories.

## Shampoo category playbook

When the product is shampoo or a closely related rinse-off hair cleanser, use [references/shampoo-9-image-framework.md](references/shampoo-9-image-framework.md) as the category-specific sequence. The approved order is: hero/brand → oil-control problem and solution → verified three-layer technology → ingredient value → fragrance experience → brand/formula/R&D story → texture/foam → usage → target user/lifestyle.

This playbook overrides the generic slot mapping for shampoo only. Keep each image's subject and composition distinct; the product pack is not required in every image. Gate every formula, ingredient, fragrance, R&D and performance claim on source evidence.
## Platform adaptation

- **Shopee Indonesia:** use clear, accurate images that match the product name and description. Community rules prohibit misleading images and off-platform contact/transaction guidance. Do not assume a white background, text overlay allowance, nine-image limit, pixel threshold or 2 MB limit without checking Seller Center.
- **TikTok Shop Indonesia:** use clear, relevant images that represent the actual product and variant. Check current category image slots, file limits and any restricted-content rules in Seller Center/Shop Academy.
- Keep the product image gallery separate from TikTok video covers and creator content.

## Script

```bash
python scripts/check_main_image.py product.jpg --platform shopee_id
python scripts/check_main_image.py product.jpg --platform tiktok_shop_id
```

Optional thresholds (`--min-px`, `--max-mb`, `--cover-min`) must be supplied only after verifying the current platform/category requirements. The script measures image properties; it does not certify platform compliance.

## Red lines

Do not fabricate product features, ratings, certifications or warranties. Do not impersonate customers or creators. Do not remove provenance markers or help bypass AI-content disclosure requirements. Use licensed image assets and disclose synthetic imagery when required.
