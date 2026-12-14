# TASK · Advertising Funnel Diagnosis · Indonesia

Diagnose each campaign/ad group independently using the user's exported report and complete unit economics. Do not import generic CTR/CVR/ATC benchmarks or estimate attributed GMV from order count × list price.

## Required input

| Field | Required | Notes |
|---|---|---|
| `platform` | Yes | `shopee_id` or `tiktok_shop_id` |
| `date_range` / `timezone` / `attribution_window` | Yes | Preserve report scope |
| `price_idr` | Yes | Actual selling price |
| `ad_groups[]` | Yes | Campaign/ad group rows |
| `impressions`, `clicks`, `spend_idr`, `orders`, `attributed_gmv_idr` | Yes | Use report values; GMV must be present |
| `add_to_cart` | Optional | If absent, do not diagnose the add-to-cart stage |
| `cost_structure` | Yes | Landed cost, platform commission, fixed fees, tax, return reserve, seller-paid shipping, creator commission if applicable |
| `current_listing` / `main_image` | Optional | Needed for specific creative/listing repair suggestions |
| `sample_thresholds` | Optional | User-defined minimum impressions/clicks and CTR/CVR warnings |
| `target_acos` | Optional | User's own target; omit if no target is set |

If commission, fixed fee or tax is missing, return `[INPUT_MISSING]` and do not issue a break-even ROAS conclusion.

## Analysis sequence

1. Validate platform, date range, attribution window, timezone, currency and report fields.
2. Report sample size. Apply only user-supplied sample thresholds; otherwise state that sufficiency needs manual review.
3. Calculate CTR, add-to-cart rate (if data exists), CVR, CPC, CPA and attributed ROAS.
4. Calculate pre-ad contribution and break-even ROAS from actual costs.
5. Locate the first weak funnel stage based on the user's own history/thresholds or the campaign's matched baseline.
6. Route creative issues to Agents 04/05, listing/offer issues to Agent 03, review/trust issues to Agent 07.
7. Produce one primary action per test window and name what must remain unchanged.

## Metric rules

- CTR = clicks ÷ impressions.
- Add-to-cart rate = add-to-cart ÷ clicks (only if both fields exist).
- CVR = orders ÷ clicks.
- CPC = ad spend ÷ clicks.
- ROAS = platform-attributed GMV ÷ ad spend.
- Break-even ROAS = 1 ÷ break-even ACOS, based on actual contribution before ads.
- Never replace missing attributed GMV with orders × list price.

## Output

1. Data scope and completeness.
2. Overall metrics with no universal benchmark unless supplied by the user.
3. Campaign-by-campaign funnel and economics.
4. Evidence-backed diagnosis.
5. P0/P1/P2 action list, risk and retest condition.
6. Variables to keep unchanged.
7. Explicit “not enough data” and missing inputs.

No automatic budget, bid, targeting or campaign changes.
