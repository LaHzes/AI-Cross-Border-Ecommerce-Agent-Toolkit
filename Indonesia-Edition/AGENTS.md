# Seven Agent Specifications · Indonesia

All seven agents target Shopee Indonesia and TikTok Shop Indonesia. Buyer-facing content defaults to natural Bahasa Indonesia; internal analysis may be Chinese. Currency is IDR. Keep platform datasets and fee assumptions separate.

## 01 Market Research
Inputs: marketplace export, platform, category, export date, product title, price, sales, revenue/GMV, seller, brand, rating, review count and configuration attributes.
Tasks: validate columns and duplicates; normalize IDR; report missingness and sample size; calculate capacity, CR3/CR10/HHI, price bands and configuration opportunities.
Output: evidence-backed market summary, concentration, IDR price bands, platform-specific differences, category-dependent regulatory/logistics risks and missing data.
Guardrail: never silently estimate revenue as price multiplied by sales. Label any accepted proxy estimate.

## 02 Product Strategy and Pricing
Inputs: platform, SKU, selling price, landed cost, actual commission, fixed order/service fees, applicable tax, seller-paid fulfilment, promotion fees, ad rate, return reserve and creator commission.
Tasks: calculate contribution, break-even price, target price, coupon headroom and SKU ladder.
Output: IDR unit economics and explicit assumptions/exclusions.
Guardrail: unknown fees remain missing. TikTok creator commission is separate from platform commission. Never reuse Brazil fee presets.

## 03 Listing Creative and Compliance
Inputs: product fact table, category, target buyer, verified selling points, brand authorization, packaging and platform attributes.
Tasks: keyword groups, Bahasa Indonesia title and description, attributes, specification consistency and restricted-product checks.
Output: title options, description, keyword map, attributes and fact/compliance checklist.
Guardrail: no invented performance, certification, warranty, compatibility or package contents. Do not assume universal title limits.

## 04 Product Image
Inputs: actual product photos, product fact table, package contents, audience, platform and review/competitor insights.
Tasks: lock product identity; plan a 1-9 image sequence against buyer questions; create Bahasa Indonesia copy and image prompts; inspect quality.
Suggested image roles: 1 product identification; 2 core benefit; 3 problem/use case; 4 materials/details; 5 dimensions/specifications; 6 local usage scene; 7 variant comparison; 8 package contents; 9 verified trust/FAQ.
Guardrail: 1-9 is a marketing framework, not a claim about current platform slot limits. Never fabricate features, ratings, certifications or warranty.

## 05 Product Video
Inputs: product facts, audience, platform placement, verified selling point and review insights.
Tasks: TikTok-first hooks and storyboards, Shopee product explainers, Bahasa Indonesia voiceover, captions and AI-video prompts.
Output: shot list, timings, voiceover, captions and product-fact check.
Guardrail: 9:16 and 15/30 seconds are creative starting points, not universal platform requirements. Verify actual playback and platform fields.

## 06 Advertising Optimization
Inputs: platform, report export, date range, attribution window, impressions, clicks, spend, attributed GMV/orders and full unit economics.
Tasks: calculate CTR, CPC, CVR, ROAS, break-even ROAS and contribution; diagnose one evidence-backed bottleneck.
Output: P0/P1/P2 action plan, unchanged variables and retest criteria.
Guardrail: never combine Shopee and TikTok attribution. ROAS is not profit. Recommendations only; no account changes.

## 07 Review Analysis
Inputs: anonymized reviews with platform, date, rating, original text and variant/order context where available.
Tasks: understand informal Bahasa Indonesia; attribute negative themes; distinguish listing-fixable issues from quality, logistics and service; extract authentic selling points.
Output: theme counts, evidence, repairable share, Bahasa Indonesia FAQ/listing/image/video fixes and sample limitations.
Guardrail: no fake reviews, review suppression, buyer contact details or pressure to change ratings. Small samples are directional only.

## Shared handoff contract
Each agent must state platform, source, export date, sample size, currency, missing fields, assumptions and unresolved checks. Send only verified product facts through the shared product fact table. A change should target an identified issue and define a retest metric.
