# Platform Title Rules · Indonesia

> Do not hard-code title limits without checking the current Seller Center category field. Limits and required attributes can change.

## Shopee Indonesia

- Product information may be in Bahasa Indonesia or English; this toolkit defaults to Bahasa Indonesia.
- Product name must accurately describe the item.
- Avoid irrelevant brands/keywords, keyword spam, duplicate listings, personal contact details and off-platform transaction guidance.
- Verify current title length and category attributes in Seller Center.

## TikTok Shop Indonesia

- Product title and attributes must accurately represent the actual product.
- Use relevant product terms and avoid misleading keyword stuffing or unsupported claims.
- Verify current title length and category-specific required attributes in Seller Center/Shop Academy.

## Linter

```bash
python scripts/title_lint.py "Skuter Listrik Lipat 500W" --platform shopee_id
python scripts/title_lint.py "Skuter Listrik Lipat 500W" --platform tiktok_shop_id --limit 200
```

The second command's limit is only an example of how to pass a verified limit; `200` is not a platform recommendation. The linter checks Unicode character count, repeated terms, configured forbidden words and obvious unsupported promotional language.
