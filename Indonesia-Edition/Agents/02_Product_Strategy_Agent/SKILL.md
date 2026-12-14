---
name: sop-ecom-pricing
description: Use for Indonesian Shopee or TikTok Shop SKU strategy, IDR pricing, margin, coupon headroom or break-even analysis with account-specific fees.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  currency: IDR
---

# 02 · Product Strategy & Pricing Agent

For positioning, use `prompts/01_product_decision.md`. For prices or coupons, use `prompts/02_pricing_and_sku.md`, `references/pricing-rules.md` and the calculation contract in [GUIDE.md](GUIDE.md). Require confirmed fee bases, exemptions and taxes. Separate creator commission. Stop affected calculations on `[INPUT_MISSING]`. No production pricing before verification.

Apply `prompts/00_system.md` for this module. For a full pack use the corresponding input and output templates under `templates/`. Use Bahasa Indonesia for buyer copy by default, Chinese for internal notes and IDR for currency. Flag missing required fields with `[INPUT_MISSING]`. Do not guess. Current user instructions take priority over Skill instructions within the authorized scope. Keep approval gates, safety and output contracts. Provide decision support only. Do not log in, publish, change prices or alter campaigns.
