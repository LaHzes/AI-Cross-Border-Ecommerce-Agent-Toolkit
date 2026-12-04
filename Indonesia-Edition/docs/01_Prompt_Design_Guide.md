# Prompt Design Guide · Indonesia Edition

This guide standardizes prompts for Shopee Indonesia and TikTok Shop Indonesia. The original Brazil SOP remains a historical source in `../../docs/电商运营SOP总框架.pdf`; Brazil-specific language, legal assumptions, fee tables and ranking rules are not active Indonesia defaults.

## Prompt contract

Every specialist prompt must define:

1. **Role** — the decision domain the Agent owns.
2. **Task** — one measurable deliverable.
3. **Input contract** — required fields, optional fields and stop conditions.
4. **Output contract** — exact sections, tables and machine-readable fields where relevant.
5. **Self-check** — product facts, platform policy, locale and numerical consistency.

## Indonesia defaults

| Item | Default |
|---|---|
| Market | Indonesia |
| Platforms | `shopee_id`, `tiktok_shop_id` only |
| Buyer-facing language | Bahasa Indonesia |
| Internal notes | Chinese |
| Currency | IDR (`Rp`) |
| Number locale | `id-ID` |
| Measurement | Metric units |
| Product facts | `spec_table` is the single source of truth |

Shopee Indonesia's community rules permit Bahasa Indonesia or English product information. Bahasa Indonesia remains the default unless the user requests English. TikTok Shop language and listing requirements should be checked against the current seller account and Shop Academy.

## Input contract

- If a required field is missing, return `[INPUT_MISSING]` and name the exact field.
- Do not infer model, material, dimensions, compatibility, certification, warranty, package contents, tax rate or platform fee.
- Preserve original exports and record platform, date range, locale, currency and source.
- Treat seller-account exports as evidence; distinguish them from estimates and assumptions.

## Platform rule contract

- Only use the two Indonesia platform keys: `shopee_id` and `tiktok_shop_id`.
- Never reuse Brazil `shopee_br`, `tiktok_br`, Mercado Livre or BRL fee presets.
- Title limits, image count/dimensions/file size, video duration and ad-product settings are dynamic. Hard-code them only after checking the relevant Seller Center field and recording a source/date.
- Fee rates depend on seller type, category, account status and optional programs. Unknown fee inputs must remain unknown, not silently become 0.

## Output quality

- Buyer copy should sound like native Bahasa Indonesia, not translated Portuguese or English.
- Use IDR formatting (`Rp 1.234.567`) and metric units.
- State which claims are supported by `spec_table`, platform exports or official rules.
- Separate facts, interpretation, recommendations and assumptions.
- For every recommendation, name the symptom, evidence, proposed change and retest metric.

## Standard prompt header

```text
Market: Indonesia
Platform: shopee_id | tiktok_shop_id
Buyer-facing language: Bahasa Indonesia
Internal analysis language: Chinese
Currency/locale: IDR / id-ID
Product fact source: spec_table
Unknown values: report [INPUT_MISSING]; never guess
Platform limits/fees: verify against current Seller Center before enforcement
```
