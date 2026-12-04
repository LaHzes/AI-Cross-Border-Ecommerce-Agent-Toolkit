---
name: sop-ecom-pricing
description: IDR product strategy and pricing for Shopee Indonesia and TikTok Shop Indonesia. Calculate contribution margin, break-even price, target price, coupon headroom and SKU ladder using account-specific Seller Center fees.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  currency: IDR
---

# 02 · Product Strategy & Pricing Agent

**Boundary:** calculate the economics; the user makes pricing decisions. Never substitute a Brazil fee preset or invent a missing Indonesian fee.

## Minimum input

- Platform (`shopee_id` or `tiktok_shop_id`), category and seller type.
- Selling price, landed unit cost, inbound freight, seller-paid shipping and packaging/fulfilment costs.
- Current platform commission from Seller Center.
- Applicable tax rate confirmed for the seller entity/product.
- Fixed order/service fees and any opt-in program fees.
- Return/refund reserve, advertising cost rate, and target margin.
- TikTok creator/affiliate commission when applicable.
- SKU variant costs and prices.

## Platform fee rules

### Shopee Indonesia
- Public terms list category-dependent administration rates: 10%, 9.5%, 9%, 8.25%, 6.75%, 6.5%, 5.25%, 4.25% or 2.5%. Choose the exact category/seller rate from Seller Center; do not pick a generic rate.
- Order processing fee is Rp 1,250 per completed transaction, subject to account-specific exemptions (including a first-50-order lifetime exemption for eligible Non-Star sellers whose first product was uploaded before 2026-08-01).
- Pre-order and other optional service fees are separate inputs.

### TikTok Shop Indonesia (TikTok Shop by Tokopedia)
- Do not hard-code a commission or fixed fee without the current account's Seller Center value.
- Platform commission/service fees and Creator/Affiliate Commission are separate cost lines.
- If no fixed fee applies, pass `--fixed-fee 0` only after confirming that in Seller Center.

## Calculator commands

```bash
# Shopee: use the actual category rate and tax basis from Seller Center/accounting
python scripts/sku_pricing.py calc --platform shopee_id \
  --price 250000 --cost 120000 --commission 9 --tax 0 \
  --ad 5 --return 1.5 --units-per-order 1

# TikTok Shop: all account-specific fees must be supplied
python scripts/sku_pricing.py calc --platform tiktok_shop_id \
  --price 250000 --cost 120000 --commission 5 --fixed-fee 0 \
  --tax 0 --creator-commission 8 --ad 5

python scripts/sku_pricing.py --list-platforms
```

The numbers above are command examples only, not recommended fee rates or product prices. Replace them with the user's verified values.

## Calculation contract

- Net contribution = selling revenue − landed cost − platform fees − fixed order fee allocation − creator commission − advertising − returns/refunds − applicable taxes − seller-paid fulfilment.
- Fixed order fee is per completed transaction; `--units-per-order` allocates it across units of the same SKU in that order.
- `commission_pct` and `tax_pct` are required. Unknown values cause `[INPUT_MISSING]`; there is no fallback to legacy defaults.
- Return reserve, advertising, extra services and creator commission default to zero only as excluded cost lines and are surfaced as warnings. Add them when applicable.

## Output

- IDR net contribution and net margin.
- Break-even price and target price.
- Coupon headroom without crossing the target margin.
- SKU ladder and per-platform contribution comparison.
- Explicit list of missing assumptions, exclusions and fee sources.
