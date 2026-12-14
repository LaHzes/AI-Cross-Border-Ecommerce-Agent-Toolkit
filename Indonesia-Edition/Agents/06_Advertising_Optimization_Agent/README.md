# 06 · Advertising Optimization Agent · Indonesia

Analyze exported Shopee Ads and TikTok Shop Ads data. Output break-even ROAS/CPC and evidence-backed P0/P1/P2 recommendations; do not change campaigns.

## Fee inputs

- Commission and tax are required.
- Shopee's fixed order fee is Rp 1,250 per completed transaction, subject to eligible exemptions.
- TikTok Shop fixed/service fees must be read from Seller Center; pass `--fixed-fee 0` only when confirmed.
- Creator/Affiliate Commission is a separate cost line.

## Quick start

```bash
python scripts/ad_metrics.py calc --platform shopee_id \
  --price 250000 --product-cost 120000 --commission 9 --tax 0 \
  --target-acos 25 --cvr 1.2
```

Replace illustrative values with current account data. ROAS is attributed GMV divided by ad spend, not profit.
