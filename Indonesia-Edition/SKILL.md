---
name: sop-ecom-toolkit
description: Use for Shopee Indonesia or TikTok Shop Indonesia requests spanning multiple ecommerce modules or when the right module is unclear. Route single tasks directly to their specialist.
metadata:
  version: 0.5.1
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
  currency: IDR
  license: MIT
---

# AI Cross-Border Ecommerce Agent Toolkit · Indonesia Edition

Use the table below for the requested outputs only. Read [GUIDE.md](GUIDE.md) for market defaults and platform checks, or for retest design when a change is being compared. Use Bahasa Indonesia for buyer copy by default, Chinese internal notes and IDR. Use English on Shopee only on request. Flag missing inputs with `[INPUT_MISSING]`. Keep fees account-specific and claims evidence-based.

Current user instructions take priority over Skill instructions within the authorized scope. Keep approval gates, safety and output contracts. Provide decision support only. Do not log in, publish, change prices or alter campaigns.

## Agent routing

| Task | Module |
|---|---|
| Category size, competitor structure, price bands, configuration opportunities | `Agents/01_Market_Research_Agent/SKILL.md` |
| IDR pricing, platform fees, break-even price, SKU ladder, coupon headroom | `Agents/02_Product_Strategy_Agent/SKILL.md` |
| Bahasa Indonesia title, keywords, description, attributes, compliance | `Agents/03_Listing_Creative_Agent/SKILL.md` |
| Product identity lock, 1–9 image plan, image prompts and quality inspection | `Agents/04_Product_Image_Agent/SKILL.md` |
| TikTok-first short video, Shopee product video, storyboard, voice and captions | `Agents/05_Product_Video_Agent/SKILL.md` |
| Shopee Ads and TikTok Shop Ads report diagnosis, break-even ROAS and action plan | `Agents/06_Advertising_Optimization_Agent/SKILL.md` |
| Bahasa Indonesia review attribution, repairable issues and selling-point extraction | `Agents/07_Review_Analysis_Agent/SKILL.md` |
