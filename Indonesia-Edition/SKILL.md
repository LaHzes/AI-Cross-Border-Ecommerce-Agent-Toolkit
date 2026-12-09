---
name: sop-ecom-toolkit
description: >-
  Indonesia-first ecommerce operations toolkit for Shopee Indonesia and TikTok Shop Indonesia.
  Covers market research, IDR pricing, Bahasa Indonesia listings, product images, short video,
  marketplace ads, review analysis, and the diagnosis → revise → retest loop.
metadata:
  version: 0.5.1
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
  currency: IDR
  license: MIT
---

# AI Cross-Border Ecommerce Agent Toolkit · Indonesia Edition

This is the umbrella Skill. Route each request to one of the seven specialist agents below, then follow that module's input contract, scripts, and safety checks.

## Default operating context

- Market: Indonesia.
- Supported marketplaces: **Shopee Indonesia** and **TikTok Shop Indonesia (TikTok Shop by Tokopedia)** only.
- Buyer-facing copy: natural **Bahasa Indonesia** by default. Shopee's community rules also permit English product information; choose English only when the user asks.
- Internal analysis: Chinese.
- Currency and number locale: **IDR (Rp), id-ID**.
- Never use Brazil/BRL/PT-BR/Mercado Livre/Amazon assumptions as active defaults. Historical Brazil examples are archived under `Legacy/Brazil/` and are not Indonesia guidance.

## Global guardrails

1. **No invented data.** Missing fields produce `[INPUT_MISSING]`. Do not fabricate sales, fees, product specifications, tax rates, or platform limits.
2. **Compliance first.** No fake orders/reviews, review manipulation, misleading claims, counterfeit goods, unauthorized brand use, or attempts to bypass marketplace review.
3. **One source of truth for product facts.** Every numeric product claim must trace to `spec_table` or verified documentation.
4. **Fees are account/category specific.** Use the current Seller Center values. Do not silently fall back to old Brazil presets or zero tax. The pricing scripts intentionally stop when required fee inputs are missing.
5. **Dynamic platform limits are not hard-coded unless verified.** Title length, image count/dimensions/file size, video duration and ad-product settings must be checked in the current Seller Center/Shop Academy.
6. **Human approval required.** The toolkit recommends actions; it does not log in to seller accounts, publish listings, change prices, or change campaign budgets.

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

## Closed-loop workflow

`01 Market Research → 02 Product Strategy → 03 Listing → 04 Images + 05 Video → Publish → 06 Ads + 07 Reviews → revise the affected module → retest`.

Change one primary cause per test window. Do not increase spend simply because impressions are low. Do not change title, price, images, and bids simultaneously unless the evidence shows they are one inseparable fix.

## Execution order

1. Read the specialist Skill.
2. Request the minimum required input (exported report, product photo, `spec_table`, cost sheet, or review export).
3. Preserve source files and metadata; record platform, date range, locale and currency.
4. Run deterministic scripts for calculations and validation. Do not claim a script passed unless it was actually run.
5. Generate buyer-facing content in Bahasa Indonesia and include a Chinese review note when useful.
6. Check the latest Seller Center rules before publishing.

## Known limitations

- Market, ad and review data must be exported by the user.
- Product image/video rendering requires a separate image or video tool.
- Platform rules and fees change. Public documentation is not a substitute for the user's current account statement.
- The original Brazil case studies are retained as historical references in `Legacy/Brazil/`; they must not be used as Indonesia benchmarks.
