# TASK · IDR Pricing and SKU Strategy

Use the pricing calculator for every SKU. Do not estimate fees from another seller or copy historical Brazil fee tables.

## Required inputs

- Platform and category.
- Landed unit cost and seller-paid fulfilment costs.
- Current platform commission.
- Fixed order fee and any exemption status.
- Applicable tax basis.
- Return/refund reserve, ad reserve, optional program fees.
- TikTok Creator/Affiliate Commission when applicable.
- Target net margin and variant costs.

Missing commission, tax or fixed fee must be reported as `[INPUT_MISSING]`. For TikTok Shop, pass `--fixed-fee 0` only if Seller Center confirms zero.

## Calculation

Run `sku_pricing.py calc` or `matrix` with the verified inputs. Preserve the JSON output as the numeric source of truth.

## Output

1. Input completeness and fee source/date.
2. Unit cost stack in IDR.
3. Net contribution and net margin by SKU.
4. Break-even price and target price.
5. Coupon headroom and price ladder.
6. Shopee vs TikTok Shop comparison using separate fee inputs.
7. Missing data and risks.

## Decision discipline

- Do not recommend a selling price until the full fee/tax basis is known.
- Distinguish platform fee from Creator/Affiliate Commission.
- State whether order-level fixed fee has been allocated across multiple units.
- Any price change requires human approval.
