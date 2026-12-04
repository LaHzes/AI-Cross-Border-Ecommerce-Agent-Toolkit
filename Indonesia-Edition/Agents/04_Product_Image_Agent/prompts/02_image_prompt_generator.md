# TASK · Product Image Prompt Generator · Indonesia

Generate one image prompt per approved image-plan slot. Preserve the product identity exactly.

## Required input

- Product identity lock (shape, colour, logo, material, dimensions, ports/buttons, accessories).
- `spec_table` and package contents.
- Image-plan slot, objective, composition and approved Bahasa Indonesia copy.
- Platform and current placement requirements, if verified.

## Prompt structure

1. **Product identity:** repeat all must-preserve details.
2. **Scene and composition:** camera angle, framing, background, props and subject placement.
3. **Lighting and material rendering:** realistic texture and accurate colour.
4. **On-image text:** exact approved Bahasa Indonesia text, with spelling preserved.
5. **Platform field:** include only verified aspect ratio, pixel dimensions, file-size and text restrictions.
6. **Negative prompt:** no extra accessories, wrong ports, altered logo, invented controls, fake badges, ratings, reviews, certifications or unsupported text.

## Shopee and TikTok Shop variants

Generate separate platform variants only when the current placement requires it. Do not assume that one platform always requires white background or forbids text while the other allows it. Verify current Seller Center rules first.

## Final checks

- Product identity is unchanged.
- All numbers and claims trace to `spec_table`.
- Bahasa Indonesia text is accurate and legible.
- No fake endorsements, certification badges, review snippets or platform logos.
- Synthetic image disclosure is handled where required.
