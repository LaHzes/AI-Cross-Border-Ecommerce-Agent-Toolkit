# AI Cross-Border Ecommerce Agent Toolkit · Indonesia Edition

**AI 跨境电商运营智能体工具箱** · Shopee Indonesia + TikTok Shop Indonesia

> v0.5.1 · Indonesia-first · Bahasa Indonesia · IDR (Rp)

## What this toolkit does

A reusable set of seven AI Agent workflows for Indonesian marketplace operations. It turns market/category exports, product facts, ad reports and authentic reviews into repeatable analysis and content workflows.

This repository is **not** a seller-account automation or publishing tool. It does not log in to Seller Center, publish listings, change prices, alter ad budgets or perform marketplace transactions.

## Supported marketplaces

| Platform | Internal key | Default buyer language | Currency |
|---|---|---|---|
| Shopee Indonesia | `shopee_id` | Bahasa Indonesia (English is also permitted for product information) | IDR / Rp |
| TikTok Shop Indonesia (TikTok Shop by Tokopedia) | `tiktok_shop_id` | Bahasa Indonesia | IDR / Rp |

Other marketplaces, including Mercado Livre, Amazon and Shopify, are not active platforms in this edition. Historical Brazil examples are preserved in [`Legacy/Brazil/`](./Legacy/Brazil/), but are not valid Indonesia benchmarks or rules.

## Seven-agent workflow

| # | Agent | Responsibility |
|---|---|---|
| 01 | [Market Research](./Agents/01_Market_Research_Agent/) | Category capacity, CR3/CR10/HHI, IDR price bands and configuration opportunities |
| 02 | [Product Strategy & Pricing](./Agents/02_Product_Strategy_Agent/) | IDR landed cost, category/account fees, break-even price, target margin and SKU ladder |
| 03 | [Listing Creative](./Agents/03_Listing_Creative_Agent/) | Bahasa Indonesia keywords, titles, descriptions, attributes and product-fact checks |
| 04 | [Product Image](./Agents/04_Product_Image_Agent/) | Product identity lock, 1–9 image strategy, image prompts and quality inspection |
| 05 | [Product Video](./Agents/05_Product_Video_Agent/) | TikTok-first short video, Shopee product video, storyboard, voiceover and captions |
| 06 | [Advertising Optimization](./Agents/06_Advertising_Optimization_Agent/) | Shopee Ads / TikTok Shop Ads funnel diagnosis, break-even ROAS/CPC and P0/P1/P2 plan |
| 07 | [Review Analysis](./Agents/07_Review_Analysis_Agent/) | Bahasa Indonesia review attribution, repairable issues and verified selling points |

```text
01 Market Research → 02 Product Strategy → 03 Listing → 04 Images + 05 Video → Publish
                                                               ↓
                                         06 Ads + 07 Reviews → revise the affected module
                                                               ↓
                                                              Retest
```

## Quick start

Python 3.10+ is sufficient for most scripts. Pillow is required for image inspection. `openpyxl` is optional for XLSX parsing.

### 1. Normalize an Indonesia marketplace export

```bash
python Agents/01_Market_Research_Agent/scripts/shaduola_parser.py \
  category-export.csv --locale id-ID -o normalized.json
```

Revenue is not silently estimated from price × sales. If the user explicitly accepts that proxy:

```bash
python Agents/01_Market_Research_Agent/scripts/shaduola_parser.py \
  category-export.csv --locale id-ID --estimate-revenue -o normalized.json
```

### 2. Calculate category metrics

```bash
python Agents/01_Market_Research_Agent/scripts/market_metrics.py \
  normalized.json --bins 10 --config-fields "Daya,Berat,Kapasitas" --format both -o report
```

### 3. Calculate IDR pricing

```bash
python Agents/02_Product_Strategy_Agent/scripts/sku_pricing.py calc \
  --platform shopee_id --price 250000 --cost 120000 \
  --commission 9 --tax 0 --ad 5 --return 1.5
```

The command values above are illustrative only. Replace them with the exact current account/category fee and tax inputs. The pricing script intentionally errors when required values are missing.

### 4. Inspect title, image and video content

```bash
python Agents/03_Listing_Creative_Agent/scripts/title_lint.py \
  "Skuter Listrik Lipat 500W untuk Mobilitas Harian" --platform shopee_id

python Agents/04_Product_Image_Agent/scripts/check_main_image.py \
  product.jpg --platform shopee_id

python Agents/05_Product_Video_Agent/scripts/video_timing.py \
  --script voiceover.txt --target 15 --format both
```

Title/image/video limits are not guessed. Pass platform thresholds only after checking the current Seller Center field. The video script's default words-per-second is a generic estimate; calibrate against actual Bahasa Indonesia voiceover.

## Indonesia-specific operating rules

- Buyer-facing copy defaults to natural Bahasa Indonesia.
- Use IDR and Indonesian number formatting (`Rp 1.234.567`).
- Shopee commission is category/seller-status dependent; order processing fee is Rp 1,250 per completed transaction subject to stated exemptions.
- TikTok Shop platform fees and Creator/Affiliate Commission are separate inputs.
- Tax is not assumed to be zero. Confirm the applicable tax basis for the seller entity and product.
- Dynamic title/image/video/ad rules must be checked in the user's current Seller Center or Shop Academy.
- No fake reviews, fake transactions, misleading product claims, unauthorized brand assets or off-platform transaction diversion.

## Official references

- [Shopee Indonesia Terms of Service](https://help.shopee.co.id/portal/4/article/71187)
- [Shopee Indonesia Community Guidelines](https://help.shopee.co.id/portal/4/article/73507)
- [Shopee Indonesia Prohibited and Restricted Items](https://help.shopee.co.id/portal/4/article/71189)
- [TikTok Shop Academy Indonesia Seller Terms](https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10001020)
- [TikTok Shop Academy Indonesia Restricted and Unsupported Products](https://seller-id.tiktok.com/university/article/agreement?identity=1&knowledge_id=10000847)

## Repository structure

```text
AI-Cross-Border-Ecommerce-Agent-Toolkit/
├── SKILL.md
├── Agents/                  # Seven specialist agents
├── docs/                    # Prompt, platform and compliance guides
├── Templates/               # Cross-agent input/output templates
├── Examples/                # Indonesia example index (real case studies pending)
├── tests/                   # Regression tests and synthetic fixtures
├── shared/                  # Shared locale/number utilities
└── Legacy/Brazil/           # Historical Brazil examples and platform assets
```

## Source and migration note

The original internal SOP supplied with the project was written for Shopee Brazil. It is retained as historical source material, not as Indonesia policy. The Indonesia edition has its own platform keys, Bahasa Indonesia defaults, IDR parsing and account-specific fee validation.

## License

MIT. See [`LICENSE`](./LICENSE).
