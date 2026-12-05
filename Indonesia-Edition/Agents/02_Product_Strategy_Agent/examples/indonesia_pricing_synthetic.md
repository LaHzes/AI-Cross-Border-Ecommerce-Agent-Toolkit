# Synthetic Example · Indonesia SKU Strategy and Pricing

> **SYNTHETIC SCENARIO ONLY.** Product cost and fee values below are invented to demonstrate the calculator. They are not current Shopee or TikTok Shop rates and must not be copied into a live listing decision.

## Example product
A fictional 600 ml stainless-steel water bottle sold as one SKU.

| Input | Illustrative value | Status |
|---|---:|---|
| Selling price | Rp 250,000 | Hypothetical |
| Landed product cost | Rp 120,000 | Hypothetical |
| Shopee commission | 9% | Hypothetical test input only |
| Completed-order fixed fee | Rp 1,250 | Must confirm applicability/exemption in Seller Center |
| Tax allocation | 0% | Hypothetical only; do not assume for a real seller |
| Creator/Affiliate Commission | Not applicable | TikTok collaboration would require a separate input |

## Calculation discipline
- Use the actual platform key: `shopee_id` or `tiktok_shop_id`.
- Obtain category/seller commission and fixed/service fees from the actual Seller Center account.
- Confirm tax treatment with the seller's accounting basis.
- Add seller-funded discounts, fulfilment, return reserve, advertising and applicable program fees.
- TikTok Creator/Affiliate Commission is a separate line, not part of platform commission.

## Decision output
Do not approve a target selling price from this synthetic example. Recalculate after all real account-specific inputs are supplied. If any required fee or tax input is missing, return `[INPUT_MISSING]` rather than silently setting it to zero.
