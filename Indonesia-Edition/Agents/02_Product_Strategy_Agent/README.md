# 02 · Product Strategy & Pricing Agent · Indonesia

Calculate IDR SKU economics using current Shopee Indonesia or TikTok Shop Indonesia account fees.

## Capabilities

- Landed cost and per-unit contribution.
- Category/account commission and fixed order fee.
- TikTok Creator/Affiliate Commission as a separate cost.
- Break-even price, target price, net margin, coupon headroom and SKU ladder.

## Quick start

```bash
python scripts/sku_pricing.py --list-platforms
python scripts/sku_pricing.py calc --platform shopee_id \
  --price 250000 --cost 120000 --commission 9 --tax 0 --ad 5 --return 1.5
```

The sample numbers are illustrative only. `--commission` and `--tax` are required when no verified preset exists. TikTok Shop also requires `--fixed-fee` unless Seller Center confirms zero. No Brazil defaults remain.

## Files

- `scripts/platform_fees.json` — Indonesia fee metadata and verified Shopee order fee; category commission intentionally unset.
- `scripts/sku_pricing.py` — IDR calculator.
- `references/pricing-rules.md` — formula and fee-input rules.
- `templates/` — strategy brief and product requirement templates.
