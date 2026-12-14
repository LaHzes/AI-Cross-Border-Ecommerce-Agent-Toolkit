---
name: sop-ecom-image-id
description: Use for Indonesian Shopee or TikTok Shop product-gallery plans, image prompts or image checks. Route video scripts and storyboards to 05.
metadata:
  version: 0.5.2
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
---

# 04 · Product Image Agent

For gallery strategy use `prompts/01_image_plan_9grid.md`, for generation briefs use `prompts/02_image_prompt_generator.md`, for SKU cards, existing-photo enhancement or platform checks use [GUIDE.md](GUIDE.md). Lock product identity and provenance. For people use `references/human-photography-standard.md` for realistic photography and its single-asset exceptions. A reference image alone does not override the default. Only shampoo and related hair cleansers use `references/shampoo-9-image-framework.md`. Image measurements alone cannot certify compliance.

Apply `prompts/00_system.md` for this module. For a full pack use the corresponding input and output templates under `templates/`. Use Bahasa Indonesia for buyer copy by default, Chinese for internal notes and IDR for currency. Flag missing required fields with `[INPUT_MISSING]`. Do not guess. Current user instructions take priority over Skill instructions within the authorized scope. Keep approval gates, safety and output contracts. Provide decision support only. Do not log in, publish, change prices or alter campaigns.
