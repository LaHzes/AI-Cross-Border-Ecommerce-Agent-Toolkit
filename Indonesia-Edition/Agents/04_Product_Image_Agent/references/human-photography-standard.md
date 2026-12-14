# Human Photography Standard · Indonesia Edition

Version: 1.0  
Applies to: Indonesia Edition image generation and visual prompts that include human characters.

## 1. Default rule

Human characters must be photorealistic real people, presented as commercial photography.

Anime, manga, cartoon, illustration, cel-shading, chibi, doll-like and CGI human characters are **prohibited by default**. They may be used only when the user explicitly requests that style in the prompt for the current asset.

The following do not count as explicit permission:
- A supplied reference image happens to contain an anime/cartoon character.
- A previous product, project or conversation used an illustrated character.
- The image model proposes an illustrated style on its own.
- A request says only “make it attractive”, “show a character”, “use a model” or “make it youthful”.

If the prompt is ambiguous, default to photorealistic humans. If the user gives conflicting visual instructions, ask one concise clarification before generation.

An explicit exception is local to the requested asset. It must not become the default for later images or videos.

## 2. Photorealism requirements

When a human appears, specify the relevant cues in the positive prompt:

### Skin and face
- Natural skin texture with subtle pores and realistic tonal variation.
- Believable human facial proportions and slight natural asymmetry.
- Natural eye size, realistic catchlights and non-exaggerated features.
- Genuine, relaxed expression; avoid the same generic AI advertising smile.
- Commercial retouching may be polished but must preserve skin texture.

### Hair
- Individual strands with realistic density, layered direction and natural shine.
- Fine flyaway hairs, irregular ends and natural variation.
- Realistic scalp/hairline transitions; avoid painted, ribbon-like or uniformly repeated strands.

### Pose and anatomy
- Relaxed, believable posture and natural body proportions.
- Hands, fingers, shoulders and neck must be anatomically plausible.
- Avoid mannequin-like poses, stiff expressions and unnaturally perfect symmetry.

### Camera and lighting
- Describe a real photographic setup: camera perspective, lens character, framing and depth of field.
- Use coherent natural window light or a believable softbox setup.
- Preserve realistic highlights, shadows, skin falloff and contact shadows.
- The person, product and environment must share a coherent light direction and colour temperature.

### Retouching and compositing
- Use restrained commercial retouching; do not erase all pores, fine lines or natural skin variation.
- Avoid plastic, wax, porcelain or airbrushed skin.
- Blend the subject into the environment with realistic edge detail, perspective, ambient light and contact shadows.
- When packaging accuracy matters, use the user's real product photo as a locked layer; do not regenerate or reinterpret the logo, label, bottle shape, colour or dimensions.
- Prefer creating the human/photo scene and product layer separately, then compositing them with consistent lighting. Keep on-image copy as a separate layout layer when exact spelling matters.

## 3. Default negative prompt

Append this negative prompt whenever a human character appears, unless the user explicitly requests a listed style for the current asset:

```text
anime, manga, cartoon, illustration, cel shading, chibi, 2D character, 3D character, CGI human, doll face, plastic skin, porcelain skin, waxy skin, airbrushed skin, over-smoothed face, oversized eyes, exaggerated facial features, overly symmetrical face, painted hair, synthetic hair strands, ribbon-like hair, uncanny valley, artificial cutout edges, mannequin pose, stiff expression, malformed hands, extra fingers
```

## 4. Copy-ready positive prompt pattern

Adapt this pattern to the target market, scene and product. Do not copy it mechanically when it conflicts with the user's requested composition.

```text
Photorealistic commercial portrait of a real adult woman, natural human facial proportions and subtle asymmetry, authentic relaxed expression, natural skin texture with subtle visible pores and realistic tonal variation, individually rendered dark hair strands with fine flyaways and natural irregularity, anatomically plausible pose and hands, photographed with a full-frame camera and a natural 50mm or 85mm portrait-lens perspective, soft believable daylight, realistic depth of field, coherent highlights and shadows, restrained professional retouching that preserves skin texture, no CGI or illustration.
```

For Indonesian-market campaigns, choose a model and styling appropriate to the intended audience and brand. Do not assume ethnicity, age, clothing or location when the user has supplied different requirements.

## 5. Final inspection checklist

- [ ] The person reads as a real photographed human at first glance.
- [ ] Skin retains natural texture; no doll, wax or plastic finish.
- [ ] Eyes and facial proportions are believable, not exaggerated.
- [ ] Hair has individual strands, flyaways and natural irregularity.
- [ ] Expression and pose feel relaxed and anatomically plausible.
- [ ] Lighting, perspective, depth of field and shadows are coherent.
- [ ] The person is integrated into the background, not pasted on.
- [ ] Product packaging is faithful to the supplied real product image.
- [ ] No anime/cartoon/illustrated human appears without explicit current-prompt authorization.
- [ ] The human-style default is applied consistently across the image set.

## 6. Scope and precedence

This document sets the default for the Indonesia Edition. A clear, explicit user request for a different human visual style overrides the default for that specific asset only. Product identity, truthful claims, licensing, provenance and platform-disclosure rules remain in force.
