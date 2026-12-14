---
name: sop-market-research
description: Use for Shopee Indonesia or TikTok Shop Indonesia category prechecks, export analysis, concentration, IDR price bands or configuration opportunities.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
  currency: IDR
---

# 01 · Market Research Agent

For entry screening, use `prompts/01_category_precheck.md`. For an export, use `prompts/02_market_analysis.md` and the data and script sections in [GUIDE.md](GUIDE.md). Separate platforms. Never infer GMV without explicit permission. Use the scripts for metrics. Report sample size, concentration, limits and missing data. The user decides market entry.

Apply `prompts/00_system.md` for this module. For a full pack use the corresponding input and output templates under `templates/`. Use Bahasa Indonesia for buyer copy by default, Chinese for internal notes and IDR for currency. Flag missing required fields with `[INPUT_MISSING]`. Do not guess. Current user instructions take priority over Skill instructions within the authorized scope. Keep approval gates, safety and output contracts. Provide decision support only. Do not log in, publish, change prices or alter campaigns.
