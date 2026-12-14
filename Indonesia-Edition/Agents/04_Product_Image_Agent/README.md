# 04 · Product Image Agent · Indonesia

Plan image sequences around buyer questions and preserve product identity across generated images.

## Default human visual rule

Human characters must default to **photorealistic real-person commercial photography**. Anime, manga, cartoon, illustration, cel-shading, doll-like or CGI human characters are prohibited unless the user explicitly requests that style in the prompt for the current asset. A reference image containing an anime character is not, by itself, permission to reproduce that style.

Use [Human Photography Standard](references/human-photography-standard.md) for natural skin and hair texture, realistic expressions, camera/lighting cues, negative prompts and the final realism checklist. Vector icons and non-human decorative graphics are allowed; people are photorealistic by default.

## 1–9 image planning

1. Product identification.
2. Verified core benefit.
3. Problem/use case.
4. Materials and construction.
5. Specifications and dimensions.
6. Indonesian usage scene.
7. Variant comparison.
8. Package contents.
9. Verified warranty, service or FAQ information.

The sequence is a creative framework, not an upload-slot limit. Use only the slots needed by the product and current platform field.

## Shampoo-specific 9-image rules

For shampoo and rinse-off hair cleansers, follow the dedicated [Shampoo 9-Image Main Gallery Framework](references/shampoo-9-image-framework.md). Its approved sequence is:

1. Product and brand hero
2. Oily-scalp / limp-hair problem and solution
3. Verified three-layer technology or formula mechanism
4. Ingredient value
5. Fragrance structure and experience
6. Brand, formula and R&D story (evidence-gated)
7. Texture and foam
8. How to use
9. Target users and lifestyle

The bottle does not need to appear in every image. Use an independent visual subject and a distinct composition for each slot; do not force all SKU sizes or packaging details into the main gallery.

## Quick start

```bash
python scripts/check_main_image.py product.jpg --platform shopee_id
python scripts/check_main_image.py product.jpg --platform tiktok_shop_id
```

The checker measures image quality and only enforces thresholds explicitly supplied by the user after verifying Seller Center. It does not certify platform compliance.
