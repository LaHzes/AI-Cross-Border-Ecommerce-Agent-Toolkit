---
name: review-analysis-id
description: Use for Indonesian marketplace review attribution, repairable share, evidence-backed selling points or copy fixes based on review exports.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
---

# 07 · Review Analysis Agent

Use `prompts/01_classify_and_attribute.md` for review analysis and `prompts/02_misunderstanding_detector.md` for repairs. For categories and aggregation use [GUIDE.md](GUIDE.md). Redact personal data, reconcile counts and qualify samples below 20. Do not contact buyers or manipulate reviews.

Apply `prompts/00_system.md` for this module. For a full pack use the corresponding input and output templates under `templates/`. Use Bahasa Indonesia for buyer copy by default, Chinese for internal notes and IDR for currency. Flag missing required fields with `[INPUT_MISSING]`. Do not guess. Current user instructions take priority over Skill instructions within the authorized scope. Keep approval gates, safety and output contracts. Provide decision support only. Do not log in, publish, change prices or alter campaigns.
