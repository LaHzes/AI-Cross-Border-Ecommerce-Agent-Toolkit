# Synthetic Example · Indonesia Market Research

> **SYNTHETIC DATA ONLY.** Every product, seller, price and sales figure below is fictional and created for workflow testing. It is not Shopee/TikTok Shop market evidence.

## Input brief
- Target: Shopee Indonesia
- Category: portable desk fans
- Export window: fictional 30-day period
- Currency: IDR
- Source: hand-authored synthetic CSV, not a live Seller Center export

## Example rows

| Product | Seller | Brand | Price (IDR) | Monthly sales |
|---|---|---|---:|---:|
| Mini Fan A | Toko A | BreezeX | 89,000 | 120 |
| Mini Fan B | Toko B | AirGo | 109,000 | 95 |
| Mini Fan C | Toko A | BreezeX | 79,000 | 160 |
| Mini Fan D | Toko C | Unbranded | 69,000 | 80 |
| Mini Fan E | Toko D | CoolDay | 129,000 | 45 |

## Analysis sequence
1. Validate whether price, seller, brand and monthly sales are present and whether rows are duplicated.
2. Normalize `Rp 89.000` style values using `id-ID` locale rules.
3. Report sample size and missing revenue coverage. Do not infer GMV from price × sales unless the user explicitly enables an estimate.
4. Calculate seller/brand concentration and price bands from the supplied sample only.
5. Separate Shopee observations from TikTok Shop observations; never combine rankings or attribution.

## Example conclusion format
- **Data:** 5 fictional product rows were supplied.
- **Interpretation:** this sample is too small and synthetic to support a market-entry decision.
- **Missing:** real export date, actual seller/category scope, revenue definition and more competitor rows.
- **Next action:** collect a real export and rerun the parser before making sourcing or pricing decisions.
