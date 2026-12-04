---
name: sop-ecom-ads-id
description: Advertising decision support for Shopee Indonesia and TikTok Shop Indonesia. Analyze exported campaign reports, calculate IDR contribution and break-even ROAS/CPC, and produce evidence-based P0/P1/P2 recommendations without changing campaigns.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  currency: IDR
---

# 06 · Advertising Optimization Agent

This is a decision-support layer, not an automation bot. It reads exports and recommends changes; it never logs into Seller Center or changes budget, bids or targeting.

## Minimum input

- Platform and actual ad product/report name.
- Date range, timezone, attribution window and currency.
- Campaign/ad group, impressions, clicks, spend, orders and attributed GMV.
- Selling price, landed cost, platform commission, order/service fees, tax, return reserve and seller-paid fulfilment.
- TikTok Creator/Affiliate commission and creator content costs when applicable.

## Rules

- Analyze Shopee and TikTok Shop separately; do not merge their attribution or funnel definitions.
- Use current account fees. The calculator requires commission and tax inputs; TikTok Shop also requires fixed fee input unless the account confirms zero.
- Creator/Affiliate Commission is a separate cost from platform commission and ad spend.
- ROAS is attributed GMV ÷ ad spend, not profit. Calculate break-even ROAS from actual contribution after all costs.
- Do not use Brazil-specific budget schedules, currencies, tax assumptions or campaign thresholds.
- Sample-sufficiency thresholds are user-configured (`--min-impressions`, `--min-clicks-zero-order`, optional CTR/CVR warnings). If thresholds are not supplied, the report warns that sample sufficiency needs manual review.

## Commands

```bash
python scripts/ad_metrics.py calc --platform shopee_id \
  --price 250000 --product-cost 120000 --commission 9 --tax 0 \
  --target-acos 25 --cvr 1.2

python scripts/ad_metrics.py diagnose --platform tiktok_shop_id \
  --file ad-report.csv --price 250000 --product-cost 120000 \
  --commission 5 --fixed-fee 0 --tax 0 --creator-commission 8 \
  --target-acos 25 --min-impressions 1000
```

All numeric values above are illustrative command examples only. Replace with verified account inputs.

## Output

1. Data scope, attribution window and missing fields.
2. Break-even ROAS and target ROAS.
3. CTR/CVR/CPC/ROAS and net contribution.
4. Evidence-backed main bottleneck.
5. P0/P1/P2 recommendations with risk, expected impact and retest condition.
6. Variables that must remain unchanged during this test.
