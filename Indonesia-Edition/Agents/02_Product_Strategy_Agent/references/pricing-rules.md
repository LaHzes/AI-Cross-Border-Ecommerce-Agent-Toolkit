# Pricing Rules · Indonesia

## Fee sources

| Fee item | Shopee Indonesia | TikTok Shop Indonesia |
|---|---|---|
| Platform commission | Category/seller dependent; choose the current Seller Center rate | Use current Seller Center account/category value; not hard-coded |
| Fixed order fee | Rp 1,250 per completed transaction under public Terms, subject to eligible exemptions | Use current Seller Center value; pass `--fixed-fee 0` only if confirmed |
| Creator/Affiliate commission | Not part of the standard platform commission input | Separate cost line; enter actual collaboration rate |
| Optional programs | Pre-order and other services may apply | Campaign, service and logistics fees may apply |
| Tax | Depends on seller entity/product/transaction; explicit input required | Depends on seller entity/product/transaction; explicit input required |

Shopee's published administration-fee options are 10%, 9.5%, 9%, 8.25%, 6.75%, 6.5%, 5.25%, 4.25% and 2.5%, depending on category. Do not select one without checking the current Seller Center category and seller status.

## Formula

`Net contribution = selling price − landed cost − percentage fees − fixed order fee allocation − fulfilment − returns/refunds − tax − advertising`.

`Break-even price = (landed cost + fixed fee per unit) ÷ (1 − all applicable percentage costs)`.

The script requires commission and tax inputs. Return, advertising, extra service and Creator/Affiliate Commission are separately surfaced; include them when applicable.

## Example CLI (illustrative values only)

```bash
python scripts/sku_pricing.py calc --platform shopee_id \
  --price 250000 --cost 120000 --commission 9 --tax 0 --ad 5
```

Do not use this example's numbers as a real fee or pricing recommendation.

## Official sources

- [Shopee Indonesia Terms of Service, section 19](https://help.shopee.co.id/portal/4/article/71187)
- [TikTok Shop Academy Indonesia Seller Terms](https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10001020)
