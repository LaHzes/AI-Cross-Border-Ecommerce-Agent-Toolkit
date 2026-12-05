# 03 · Listing Creative Agent · Indonesia

Create natural Bahasa Indonesia product titles, descriptions, keyword groups and category attributes for Shopee Indonesia and TikTok Shop Indonesia.

## Guardrails

- `spec_table` is the only source for product numbers and capabilities.
- No unsupported certifications, guarantees, compatibility or comparative claims.
- Title length is not hard-coded; pass `--limit` only after checking the current category field in Seller Center.
- Shopee Indonesia product information may use Bahasa Indonesia or English; Bahasa Indonesia is the default.

## Quick start

```bash
python scripts/title_lint.py "Skuter Listrik Lipat 500W" --platform shopee_id
python scripts/spec_consistency.py --spec spec_table.csv --title "Skuter Listrik 500W"
```

## Files

- `scripts/title_lint.py` — title quality checks for the two Indonesia platforms.
- `scripts/spec_consistency.py` — numeric fact traceability.
- `references/platform-title-rules.md` — verified and unverified rule boundaries.
- `prompts/` and `templates/` — listing generation workflow.
