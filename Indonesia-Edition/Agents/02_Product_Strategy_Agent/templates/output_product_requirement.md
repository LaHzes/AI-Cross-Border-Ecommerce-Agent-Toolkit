# Product Requirement · Indonesia

**Product:** `<product_name>`
**Platform:** `shopee_id` / `tiktok_shop_id`
**Market:** Indonesia
**Currency:** IDR (Rp)
**Decision owner/date:** `<owner / date>`

## 0. One-sentence product decision

> Product for `<buyer>`, led by `<one verified selling point>`, with `<configuration>`, at `<IDR target price>`, while controlling `<main risk>`.

## 1. Product role and configuration

| Dimension | Proposed choice | Evidence | Company capability |
|---|---|---|---|
| Store role | Traffic / profit / test / long-tail | | |
| Differentiation | Standard / differentiated | | |
| Promotion role | Main / test | | |
| Core configuration | | Market data + `spec_table` | |

## 2. Selling points and risk controls

| Level | Selling point | Evidence | Use |
|---|---|---|---|
| Primary (one only) | | | Title/image/video |
| Secondary | | | Description/detail image |
| Supporting facts | | | FAQ/specification |
| Claims to avoid | | | Block |

## 3. Unit cost stack (IDR)

| Cost item | Rp/unit | Source |
|---|---:|---|
| Purchase/manufacturing | | |
| Inbound freight/customs | | |
| Packaging/handling | | |
| Warehouse/fulfilment | | |
| Seller-paid shipping | | |
| Other cost | | |
| **Landed cost** | | |

## 4. Platform fee inputs

| Fee | Value | Basis/source/date |
|---|---:|---|
| Platform commission | | Seller Center category/account rate |
| Fixed order fee | | Per completed order |
| Extra platform/program fees | | Seller Center |
| Creator/Affiliate Commission (TikTok, if applicable) | | Collaboration/Seller Center |
| Applicable tax | | Accounting/tax record |
| Return/refund reserve | | Seller estimate |
| Advertising reserve | | Seller target |

Unknown values remain `null`; do not assume zero.

## 5. Price and margin calculations

Use `sku_pricing.py` output as the numeric source of truth.

| SKU | Selling price | Landed cost | Commission | Fixed fee allocation | Tax | Creator fee | Ad/return reserve | Net contribution | Net margin |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| | | | | | | | | | |

- Break-even price: `<Rp>`
- Target price: `<Rp>`
- Coupon headroom: `<Rp>`
- Units per order used to allocate fixed order fee: `<n>`

## 6. SKU ladder

| SKU role | Configuration | Price (Rp) | Net margin | Purpose |
|---|---|---:|---:|---|
| Entry | | | | |
| Main | | | | |
| Premium | | | | |
| Bundle | | | | |

## 7. Pre-launch questions

| Question | Answer | Status / follow-up |
|---|---|---|
| Target buyer | | |
| One primary selling point | | |
| Main competitors | | |
| Target IDR price band | | |
| Main SKU | | |
| Minimum acceptable contribution | | |
| Suitable for ad test? | | |
| Main after-sales risk | | |

## 8. Handoff fields

```yaml
product_type: {role: "", differentiation: "", promo_role: ""}
final_config: {}
core_selling_point: ""
secondary_points: []
forbidden_words_seed: []
risk_mitigation: []
after_sales_commitment: ""
break_even_price_idr: null
target_price_idr: null
break_even_roas: null
```

## 9. Approval

- [ ] Commission and fixed fees verified.
- [ ] Applicable tax confirmed.
- [ ] All SKU costs and price calculations reproduced.
- [ ] Warranty/service promises match actual capacity.
- [ ] User approved any price or promotion change.
