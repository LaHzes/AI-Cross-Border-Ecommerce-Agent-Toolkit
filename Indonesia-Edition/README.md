# Indonesia Edition

Version 0.5.1. This is a parallel, independently maintained edition for Shopee Indonesia and TikTok Shop Indonesia (TikTok Shop by Tokopedia).

The original Brazil-oriented toolkit remains at the repository root and is not rewritten by this edition. This directory has its own agent specifications, configuration, scripts and tests.

## Operating defaults
- Market: Indonesia
- Platforms: shopee_id and tiktok_shop_id only
- Buyer-facing language: Bahasa Indonesia
- Internal working language: Chinese
- Currency: IDR (Rp), Indonesian number format
- Analyze each marketplace separately; do not merge attribution, fee or sales definitions.

## Seven-agent workflow
01 Market research -> 02 Product strategy and pricing -> 03 Listing -> 04 Product images -> 05 Product video -> publish -> 06 Ads and 07 Reviews -> revise the affected module -> retest.

## Contents
- AGENTS.md: scope, inputs, outputs and guardrails for all seven agents
- config/platform_fees.json: account-specific fee inputs; unknown values remain null
- shared/locale_numbers.py: Indonesian number parsing
- scripts/: reusable CSV, pricing, listing, ads, review and media utilities
- tests/: standard-library regression tests

## Quick start
Python 3.10+ is recommended. Run tests from this directory:
python -m unittest discover -s tests -v

Example IDR parsing:
python -c "from shared.locale_numbers import parse_localized_number; print(parse_localized_number('Rp 1.234.567'))"

Example pricing:
python scripts/pricing.py --platform shopee_id --price 250000 --cost 120000 --commission 9 --tax 0 --fixed-fee 1250

The numeric values are examples only. Replace them with the actual seller-account/category values. Passing tax=0 is an explicit assumption, not a default recommendation.

## Fee and compliance policy
Shopee fees depend on category, seller type and applicable programs. The configuration deliberately does not select a commission rate automatically. The Rp 1,250 order processing fee must be checked for current applicability and account exemptions. TikTok Shop platform fees and creator/affiliate commission are separate inputs and must be read from the current Seller Center. Tax is not presumed to be zero.

Dynamic title, image, video, restricted-product and ad rules must be checked against the current Seller Center or Shop Academy before publishing. Scripts provide checks and decision support; they do not certify platform compliance or operate seller accounts.

## Safety and data integrity
No fabricated sales, reviews, certifications, product claims or guarantees. Do not divert transactions off-platform, manipulate reviews, or use unauthorized brand/creator assets. Keep raw exports and record source, platform, date range, currency and attribution window.

## Sources
- Shopee Indonesia Terms: https://help.shopee.co.id/portal/4/article/71187
- Shopee Indonesia Community Guidelines: https://help.shopee.co.id/portal/4/article/73507
- TikTok Shop Academy Indonesia Seller Terms: https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10001020
- TikTok Shop Academy Indonesia Restricted Products: https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10000847
