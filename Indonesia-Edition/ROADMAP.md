# Roadmap · Indonesia Edition

## Active scope

Only Shopee Indonesia (`shopee_id`) and TikTok Shop Indonesia (`tiktok_shop_id`) are active platforms. All features use Bahasa Indonesia and IDR defaults. No seller-account action is automated.

## Priorities

| Priority | Work | Status |
|---|---|---|
| P0 | IDR / id-ID parsing and tests | In this migration |
| P0 | Shopee category-specific commission input and Rp 1,250 order fee | In this migration; category rate remains user-supplied |
| P0 | TikTok Shop commission/fixed fee/Creator Commission as explicit inputs | In this migration |
| P0 | Remove Brazil defaults and unsupported active platform keys | In this migration |
| P1 | Build anonymized Indonesia case studies from actual user exports | Pending user data |
| P1 | Add category-specific fee import from user Seller Center exports | Pending field schema and sample export |
| P1 | Validate title/image/video limits from current Seller Center fields | Pending verified category/account examples |
| P2 | Optional API connectors for Shopee and TikTok Shop | Research permissions, official API access and user approval first |
| P2 | Dashboard for cross-platform unit economics | After fee/data schemas stabilize |

## Data requirements before adding Indonesia case studies

- Platform and category.
- Export date, date range and source.
- Anonymized product/competitor fields.
- Actual IDR prices and sales metrics with definitions.
- Current account fee statement and tax basis for pricing examples.
- Explicitly mark estimates, proxies and missing values.

## Historical scope

The previous Brazil roadmap, examples and platform-specific assumptions are retained in Git history and `Legacy/Brazil/`. They are not active implementation targets for this edition.
