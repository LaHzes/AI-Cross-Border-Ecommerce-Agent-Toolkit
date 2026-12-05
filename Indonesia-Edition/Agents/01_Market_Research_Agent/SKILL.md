---
name: sop-market-research
description: Indonesia category research for Shopee Indonesia and TikTok Shop Indonesia. Normalize exported category data, calculate market capacity, CR3/CR10/HHI, IDR price bands and configuration tables, then interpret entry opportunities and risks.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
  currency: IDR
---

# 01 · Market Research Agent

**Boundary:** scripts calculate; the Agent interprets. Never invent missing metrics or decide market entry on the user's behalf.

## Minimum input

1. Shopee Indonesia or TikTok Shop Indonesia category export (CSV/XLSX).
2. Platform, category, source and export date.
3. Preferably: product title, price, monthly sales, monthly revenue/GMV, seller, brand, rating, review count and URL.
4. Optional configuration fields (e.g. wattage, capacity, size, material).

## Indonesia data rules

- Default locale is `id-ID`; currency is IDR (`Rp 1.234.567`). English exports can use `--locale en-US`.
- Indonesian aliases include `Nama Produk`, `Harga`, `Penjualan Bulanan`, `Omzet Bulanan`, `Penjual`, `Merek`, `Ulasan`, and `Kategori`.
- Revenue is **not** silently estimated from price × sales. Use `--estimate-revenue` only when the user accepts that proxy and label the result as estimated.
- Analyze Shopee and TikTok Shop exports separately. Their traffic, attribution, listing and sales definitions may differ.
- Preserve raw exports and report sample count, missing fields, duplicate rows and export date.

## Workflow

1. Profile and normalize the export:
   `python scripts/shaduola_parser.py export.csv --locale id-ID -o normalized.json`
2. If the user explicitly accepts estimated revenue:
   `python scripts/shaduola_parser.py export.csv --locale id-ID --estimate-revenue -o normalized.json`
3. Calculate market capacity, CR3/CR10/HHI, price bands and configuration tables:
   `python scripts/market_metrics.py normalized.json --bins 10 --config-fields "Daya,Berat,Kapasitas" --format both -o report`
4. Interpret the evidence: market capacity, brand/seller concentration, IDR price bands, configuration opportunity, return/logistics risks and category-specific Indonesian compliance.
5. Hand the viable price/configuration ranges to Agent 02.

## Interpretation discipline

- High brand concentration is not automatically a brand moat; inspect actual brands and sales shares.
- High listing count with low average sales may indicate crowded supply, not demand.
- A price-band valley is a mathematical boundary, not proof of profitability. Compare it with landed cost and both platforms' actual fees.
- Small samples and single bestsellers can distort configuration averages. Always show sample size and top-item concentration.
- Regulatory checks (e.g. SNI, BPOM, halal labeling or import permits) are category-dependent. Do not apply them as universal requirements.

## Output

1. Executive summary and data-quality caveats.
2. Market capacity and demand signals supported by the export.
3. Brand and seller CR3/CR10/HHI.
4. IDR price bands and configuration cross-table.
5. Shopee vs TikTok Shop differences (separate datasets).
6. Indonesia category, logistics, returns and compliance risks.
7. Missing data and next actions.

## Script limitations

The parser defaults to `id-ID`. Synthetic fixtures are for parser smoke tests only, not real Indonesian market data. The legacy Brazil examples are in `Legacy/Brazil/`.
