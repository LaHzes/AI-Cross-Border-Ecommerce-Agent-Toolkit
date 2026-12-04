# Platform Output Specification · Indonesia

> Scope: Shopee Indonesia and TikTok Shop Indonesia only. Rules below distinguish verified public policy from fields that must be checked in the user's current Seller Center. Last checked: 2026-12-04.

## 1. Supported platforms

| Platform key | Platform | Buyer-facing language default | Currency |
|---|---|---|---|
| `shopee_id` | Shopee Indonesia | Bahasa Indonesia (English is also permitted for product information) | IDR / Rp |
| `tiktok_shop_id` | TikTok Shop Indonesia (TikTok Shop by Tokopedia) | Bahasa Indonesia | IDR / Rp |

No active support is configured for Mercado Livre, Amazon, Shopify or Brazil marketplaces in this edition.

## 2. Listing fields and title limits

| Field | Shopee Indonesia | TikTok Shop Indonesia |
|---|---|---|
| Product title max characters | Verify in current Seller Center category field; not hard-coded | Verify in current Seller Center category field; not hard-coded |
| Required category attributes | Current Seller Center category template | Current Seller Center category template / Shop Academy |
| Product language | Bahasa Indonesia or English | Check current Shop Academy and seller listing fields |
| Product facts | Must accurately describe the item for sale | Must be complete and accurate for the item for sale |
| Keyword use | Relevant only; unrelated brands/keywords and repeated spam terms are prohibited | Relevant, accurate product information; avoid misleading keyword stuffing |

The title linter deliberately has no default character limit. Pass `--limit` only after verifying the exact limit for the current category and account.

## 3. Product images

| Check | Shopee Indonesia | TikTok Shop Indonesia |
|---|---|---|
| Image accuracy | Photos, name and description must match the actual product | Images must represent the actual product and variant |
| Image quality | Use clear, high-quality product photos | Use clear, relevant, high-quality product photos |
| Image count / dimensions / file size | Verify current Seller Center upload fields | Verify current Seller Center upload fields |
| Background / text overlays | Do not assume a universal white-background or text-overlay rule | Do not assume a universal white-background or text-overlay rule |
| Off-platform contact/transaction guidance | Prohibited in product information and images | Follow current platform policy; do not route buyers off-platform |

The image checker measures dimensions, aspect ratio, subject coverage, edge background and file size. It does not certify platform compliance unless the user supplies verified thresholds.

## 4. Product video and creator content

- 15s and 30s are creative test formats, not hard platform duration requirements.
- 9:16 is a common mobile-first creative starting point, not a platform guarantee.
- Verify upload duration, aspect ratio, resolution, codec and cover-image fields in Seller Center.
- Creator partnerships and commercial content must follow TikTok Shop's disclosure requirements.
- Music, voice, video and image assets must be licensed for the intended commercial use.

## 5. Fees and pricing

### Shopee Indonesia

Public Shopee Terms of Service section 19 states:
- Administration fee is category-dependent. The published rate options include 10%, 9.5%, 9%, 8.25%, 6.75%, 6.5%, 5.25%, 4.25% and 2.5%.
- Order processing fee is Rp 1,250 per completed transaction.
- Eligible Non-Star sellers whose first product was uploaded before 2026-08-01 may have a lifetime first-50-completed-order processing-fee exemption.
- Pre-order and other optional service fees may apply separately.

Select the actual category/seller rate and exemption status from the current account. Do not treat the list as one universal commission rate.

### TikTok Shop Indonesia

Use the current TikTok Shop Seller Center/Shop Academy fee values. The toolkit does not hard-code an account/category commission or fixed fee. Creator/Affiliate Commission is a separate cost from platform fees and advertising spend.

### Tax

Tax depends on seller entity, product, transaction and import arrangement. The pricing tools require an explicit tax input; `--tax 0` means the user has confirmed zero tax allocation for this model, not that Indonesia has no applicable taxes.

## 6. Official policy sources

- [Shopee Indonesia Terms of Service](https://help.shopee.co.id/portal/4/article/71187) — seller fees, section 19.
- [Shopee Indonesia Community Guidelines](https://help.shopee.co.id/portal/4/article/73507) — product language, accurate information, image quality, spam and off-platform transaction guidance.
- [Shopee Indonesia Prohibited and Restricted Items](https://help.shopee.co.id/portal/4/article/71189) — restricted goods and category controls.
- [TikTok Shop Academy Indonesia Seller Terms](https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10001020) — TikTok Shop / Tokopedia seller service terms.
- [TikTok Shop Academy Indonesia Restricted and Unsupported Products](https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10000847) — product restrictions.

Dynamic fields must be checked again before publishing or calculating live profit.
