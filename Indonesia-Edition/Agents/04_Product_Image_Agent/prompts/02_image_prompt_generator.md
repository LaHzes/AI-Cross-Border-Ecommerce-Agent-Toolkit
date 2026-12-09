# TASK · Product Image Prompt Generator · Indonesia

Generate one image prompt per approved image-plan slot. Preserve the product identity exactly.

## Required input

- Product identity lock (shape, colour, logo, material, dimensions, ports/buttons, accessories).
- `spec_table` and package contents.
- Image-plan slot, objective, composition and approved Bahasa Indonesia copy.
- Platform and current placement requirements, if verified.

## Human photography default (mandatory when people appear)

Unless the user explicitly requests anime/cartoon/illustration in the prompt for the current asset, describe every human subject as a photorealistic real person photographed for a commercial campaign. Include appropriate realism cues in the positive prompt:

- Natural skin texture, visible but subtle pores, realistic tonal variation; no plastic/wax/porcelain skin or heavy beauty-filter smoothing.
- Believable facial proportions and natural asymmetry; normal eye size, realistic catchlights and a genuine expression.
- Individual hair strands, natural density, flyaways and irregular ends; avoid painted or synthetic-looking hair.
- Relaxed, anatomically plausible posture, hands and fingers; candid expression rather than a mannequin pose.
- Real camera perspective, lens-based depth of field, coherent key/fill light, natural shadows and contact shadows.
- Restrained commercial retouching that preserves human texture.

A reference image containing an anime/cartoon person does not override this default. The negative prompt must include the human-style exclusions in `references/human-photography-standard.md` unless the current user prompt explicitly asks for one of those styles.

## Prompt structure

1. **Product identity:** repeat all must-preserve details.
2. **Scene and composition:** camera angle, framing, background, props and subject placement.
3. **Human realism (when applicable):** real-person photography cues above; reference the shared photography standard.
4. **Lighting and material rendering:** realistic texture and accurate colour.
5. **On-image text:** exact approved Bahasa Indonesia text, with spelling preserved.
6. **Platform field:** include only verified aspect ratio, pixel dimensions, file-size and text restrictions.
7. **Negative prompt:** no anime/cartoon human, CGI/doll-like face, artificial skin/hair, extra accessories, wrong ports, altered logo, invented controls, fake badges, ratings, reviews, certifications or unsupported text—unless the user explicitly requests a specific visual style for this asset.

## Shopee and TikTok Shop variants

Generate separate platform variants only when the current placement requires it. Do not assume that one platform always requires white background or forbids text while the other allows it. Verify current Seller Center rules first.

## Final checks

- Product identity is unchanged.
- All numbers and claims trace to `spec_table`.
- Bahasa Indonesia text is accurate and legible.
- Human subjects look like real photographed people unless the current user explicitly requested another style.
- No fake endorsements, certification badges, review snippets or platform logos.
- Synthetic image disclosure is handled where required.
