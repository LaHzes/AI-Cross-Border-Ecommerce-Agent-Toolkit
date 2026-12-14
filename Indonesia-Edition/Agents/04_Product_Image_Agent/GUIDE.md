## Core principle

Plan images to support the buyer's decision sequence, not to fill nine slots. The 1–9 image framework is a creative planning model, not a claim about either platform's current upload-slot limit.

## Default human photography standard

**Default: every human character in a generated image must look like a real person photographed by a camera. Anime, manga, cartoon, illustrated, cel-shaded, doll-like or CGI human characters are prohibited unless the user explicitly requests that style in the prompt for the current asset.**

- A reference image that happens to contain an anime/cartoon character, an old project asset, or an earlier conversation does not by itself authorize anime output.
- If the intended human style is unclear, use photorealistic commercial photography. Ask only when the user gives conflicting instructions.
- Infographic icons, diagrams and non-human decorative illustrations may remain graphic/vector elements; any depicted person defaults to photorealistic.
- Do not carry an explicit anime exception from one asset into later assets. It applies only to the asset the user specified.

Follow [references/human-photography-standard.md](references/human-photography-standard.md) for prompt wording, realism cues, negative prompts and final inspection.

## Product identity lock

Record the actual product type, shape, color, logo/text, materials, dimensions, ports/buttons, included accessories and features that must not change. Reuse these constraints in every image prompt to prevent product drift. Use the supplied real product photograph as a locked visual layer whenever exact packaging fidelity matters; do not ask the image model to redraw logos, labels or product geometry.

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

## Buyer value, variants and existing photos

For a new product or repositioning, distinguish buyer, user and influencer. Map a verified feature to an observable experience, buyer value and visual evidence. Focus on one main value and two or three supported points. Reuse confirmed briefs for scoped edits.

For a full gallery, default to nine separate high-resolution square images when appropriate for the category, brief and channel. Use the highest available quality within the authorized settings. Give each image one purchase question and evidence. Vary compositions while keeping the same model where continuity helps. Preserve actual packshots and printed labels. Avoid mixed languages in added copy. Keep branded spelling. Do not substitute a collage.

For SKU cards, keep a consistent layout. Aim for recognition within one or two seconds through name, size, quantity and the key difference. Allocate space by bundle value and subject importance. Check actual accessory counts against each variant.

For existing-image enhancement only, use product-image-upscaler when available. Preserve the original, structure, materials, labels and provenance. Check crop permission, target dimensions, halos and mobile readability. Report illegible facts instead of inventing detail. Diagnosis alone does not authorize editing. Technical quality does not establish compliance.
