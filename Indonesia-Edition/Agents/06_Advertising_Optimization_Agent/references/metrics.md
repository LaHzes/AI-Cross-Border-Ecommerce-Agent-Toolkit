# Advertising Metrics · Indonesia

## Required inputs

| Input | CLI | Meaning |
|---|---|---|
| Selling price | `--price` | IDR selling price per unit |
| Landed product cost | `--product-cost` | IDR cost per unit |
| Platform commission | `--commission` | Current Seller Center category/account rate |
| Fixed order fee | `--fixed-fee` | IDR per completed order; required when not configured |
| Applicable tax | `--tax` | Seller/accounting-confirmed tax allocation rate |
| Return reserve | `--return` | Seller-estimated return/refund loss rate |
| Extra service fees | `--extra-pct` | Other applicable platform/program percentage costs |
| Creator/Affiliate Commission | `--creator-commission` | TikTok creator/affiliate cost, separate from platform fee |

## Formulas

- CTR = clicks ÷ impressions.
- CVR = orders ÷ clicks.
- CPC = ad spend ÷ clicks.
- ROAS = attributed GMV ÷ ad spend.
- Break-even ACOS = pre-ad contribution ÷ selling price.
- Break-even ROAS = 1 ÷ break-even ACOS.
- Affordable CPC = selling price × CVR × target ACOS.

ROAS is attributed GMV, not profit. Always include attribution window and refunds/returns when available.

## Input parsing

The calculator accepts IDR values such as `Rp 1.234.567`, `1.234.567`, `Rp 1.234.567,00` and plain numeric input. Preserve the raw export and verify the normalized values.
