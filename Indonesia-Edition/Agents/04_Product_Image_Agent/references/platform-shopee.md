# Shopee Indonesia · Product Image Reference

> This reference records verified general policy, not a complete technical upload specification. Check the current Seller Center category field for image count, pixel dimensions, file size, aspect ratio and text-overlay limits.

## Verified content principles

- Product photos should be clear and high quality.
- Photos, product name and description must match the actual item being sold.
- Product information should be clear and detailed.
- Product information may use Bahasa Indonesia or English.
- Do not place personal contact details, external social handles or off-platform transaction directions in product images/listings.
- Do not use irrelevant brand names, unrelated keywords or misleading imagery.

## Not hard-coded

The toolkit does not assume a universal white-background requirement, 9-image upload limit, 20% text coverage, 2 MB file cap, minimum pixel count or ranking weight for the first 30 title characters. Verify the exact current field in Seller Center.

## Inspection command

```bash
python scripts/check_main_image.py product.jpg --platform shopee_id
```

The script reports image measurements and manual checks. It does not certify marketplace compliance.

## Official source

[Shopee Indonesia Community Guidelines](https://help.shopee.co.id/portal/4/article/73507)
