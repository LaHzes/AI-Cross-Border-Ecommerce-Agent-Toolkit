# TASK · Budget and ROI Model · Indonesia

Build a decision model from the user's actual unit economics and ad export. Do not execute budget changes.

## A. Unit economics (IDR)

| Item | Amount (Rp) | % of selling price | Source |
|---|---:|---:|---|
| Selling price | | 100% | |
| Landed product cost | | | |
| Inbound / fulfilment | | | |
| Seller-paid shipping | | | |
| Platform commission | | | Seller Center |
| Fixed order fee allocation | | | Seller Center |
| Creator/Affiliate Commission (TikTok, if applicable) | | | |
| Applicable tax | | | Accounting / tax record |
| Return/refund reserve | | | Seller estimate |
| **Pre-ad contribution** | | | |

If platform commission, fixed fee or tax is unknown, return `[INPUT_MISSING]` and do not calculate break-even ROAS.

## B. Break-even and target metrics

- Break-even ACOS = pre-ad contribution ÷ selling price.
- Break-even ROAS = 1 ÷ break-even ACOS.
- Target ROAS = 1 ÷ target ACOS.
- Affordable CPC = selling price × CVR × target ACOS.

Clearly distinguish attributed GMV, ad spend and net contribution. Include the report's attribution window and refund/return limitations.

## C. Budget recommendation

| Campaign | Current spend | ROAS | Break-even ROAS | Sample sufficiency | Recommendation | Retest |
|---|---:|---:|---:|---|---|---|
| | | | | | | |

Do not use universal minimum budgets or daypart schedules. Any suggested budget change is a human-reviewed experiment, not an automatic action.

## D. Retest contract

- Main symptom:
- Evidence:
- One primary change:
- Variables to keep unchanged:
- Observation window:
- Success metric:
- Stop/rollback condition:

## E. Platform separation

Create separate sections for Shopee Ads and TikTok Shop Ads. Do not combine platform attribution or creator/affiliate sales with paid-ad sales unless the source report explicitly defines the same attribution basis.
