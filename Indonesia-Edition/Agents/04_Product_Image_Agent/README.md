# 04 · Product Image Agent · Indonesia

Plan image sequences around buyer questions and preserve product identity across generated images.

## 1–9 image planning

1. Product identification.
2. Verified core benefit.
3. Problem/use case.
4. Materials and construction.
5. Specifications and dimensions.
6. Indonesian usage scene.
7. Variant comparison.
8. Package contents.
9. Verified warranty, service or FAQ information.

The sequence is a creative framework, not an upload-slot limit. Use only the slots needed by the product and current platform field.

## Quick start

```bash
python scripts/check_main_image.py product.jpg --platform shopee_id
python scripts/check_main_image.py product.jpg --platform tiktok_shop_id
```

The checker measures image quality and only enforces thresholds explicitly supplied by the user after verifying Seller Center. It does not certify platform compliance.
