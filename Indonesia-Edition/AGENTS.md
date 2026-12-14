# Indonesia Edition · Seven-Agent Index

Version 0.5.1. This directory is the complete, independently maintained Indonesia edition. The authoritative full workflows are in each Agent’s `SKILL.md`, `prompts/`, `templates/`, `references/`, `scripts/` and `README.md`.

## Scope and completion
The user's current instructions take priority over Skill instructions within authorized scope. Retain safety, privacy, approval gates and required output contracts. If these conflict, clarify only the affected decision.
Use the relevant module for the requested deliverable. Reuse verified inputs. Report missing fields and finish independent work without inventing facts or claiming unperformed checks.
Keep changes inside Indonesia-Edition on feature/indonesia-edition. Brazil, shared files outside this edition, main, PR readiness, merging and publication require separate approval.

## Default scope
- Market: Indonesia
- Platforms: Shopee Indonesia (`shopee_id`) and TikTok Shop Indonesia (`tiktok_shop_id`) only
- Buyer-facing language: Bahasa Indonesia
- Internal analysis: Chinese
- Currency: IDR (Rp), locale `id-ID`

## Agent routing
1. `Agents/01_Market_Research_Agent/` — category research, competitor structure, market capacity, IDR price bands and configuration opportunities.
2. `Agents/02_Product_Strategy_Agent/` — SKU strategy, landed costs, account/category fees, break-even and target pricing.
3. `Agents/03_Listing_Creative_Agent/` — Bahasa Indonesia keywords, titles, descriptions, attributes and product-fact consistency.
4. `Agents/04_Product_Image_Agent/` — product identity lock, 1–9 image strategy, prompts and image-quality checks.
5. `Agents/05_Product_Video_Agent/` — TikTok-first short videos, Shopee product videos, storyboards, voiceover and captions.
6. `Agents/06_Advertising_Optimization_Agent/` — separate Shopee/TikTok Ads diagnosis, ROAS/CPC economics and retest actions.
7. `Agents/07_Review_Analysis_Agent/` — Indonesian-language review attribution, repairable issues and verified selling points.

## Guardrails
- Do not use Brazil/BRL/PT-BR or old Brazil platform fees as Indonesian defaults. Historical Brazil materials are under `Legacy/Brazil/`.
- Never fabricate product facts, sales, fees, taxes, reviews, certifications or platform limits.
- Seller Center fees and dynamic publishing rules must be checked for the actual account/category.
- TikTok Creator/Affiliate Commission is separate from platform fees.
- Synthetic fixtures are for tests only; they are not market research.
- This edition provides decision support only. It does not log in, publish, change prices or alter advertising campaigns.
- Do not use this version for production fee calculations until the store-specific fee and tax inputs have been verified.

## Human visual generation default
- Across Indonesia Edition image and video prompts, every human character defaults to photorealistic real-person photography.
- Anime, manga, cartoon, illustrated, cel-shaded, chibi, doll-like or CGI human characters are prohibited unless the user explicitly requests that style in the prompt for the current asset.
- A reference image that merely contains anime/cartoon art, or historical project context, is not explicit authorization. If ambiguous, default to photorealistic humans; ask only if the user gives conflicting instructions.
- A one-asset exception does not carry forward to subsequent assets.
- Follow `Agents/04_Product_Image_Agent/references/human-photography-standard.md` for positive/negative prompt cues and quality inspection.
