## Default operating context

- Market: Indonesia.
- Supported marketplaces: **Shopee Indonesia** and **TikTok Shop Indonesia (TikTok Shop by Tokopedia)** only.
- Buyer-facing copy: natural **Bahasa Indonesia** by default. Shopee's community rules also permit English product information; choose English only when the user asks.
- Internal analysis: Chinese.
- Currency and number locale: **IDR (Rp), id-ID**.
- Never use Brazil/BRL/PT-BR/Mercado Livre/Amazon assumptions as active defaults. Historical Brazil examples are archived under `Legacy/Brazil/` and are not Indonesia guidance.

## Global guardrails

1. **No invented data.** Missing fields produce `[INPUT_MISSING]`. Do not fabricate sales, fees, product specifications, tax rates, or platform limits.
2. **Compliance first.** No fake orders/reviews, review manipulation, misleading claims, counterfeit goods, unauthorized brand use, or attempts to bypass marketplace review.
3. **One source of truth for product facts.** Every numeric product claim must trace to `spec_table` or verified documentation.
4. **Fees are account/category specific.** Use the current Seller Center values. Do not silently fall back to old Brazil presets or zero tax. The pricing scripts intentionally stop when required fee inputs are missing.
5. **Dynamic platform limits are not hard-coded unless verified.** Title length, image count/dimensions/file size, video duration and ad-product settings must be checked in the current Seller Center/Shop Academy.
6. **Human approval required.** The toolkit recommends actions; it does not log in to seller accounts, publish listings, change prices, or change campaign budgets.

## Closed-loop workflow

`01 Market Research → 02 Product Strategy → 03 Listing → 04 Images + 05 Video → Publish → 06 Ads + 07 Reviews → revise the affected module → retest`.

Change one primary cause per test window. Do not increase spend simply because impressions are low. Do not change title, price, images, and bids simultaneously unless the evidence shows they are one inseparable fix.

## Completion criteria

Reuse supplied inputs. Ask only for gaps that affect the requested result. Preserve source files, metadata, locale, currency, platform and date range. Run deterministic calculations and applicable validations. Report checks run, failures and unresolved fields. Use Bahasa Indonesia for buyer copy and Chinese for internal notes. Verify current Seller Center rules before any release recommendation.

## Known limitations

- Market, ad and review data must be exported by the user.
- Product image/video rendering requires a separate image or video tool.
- Platform rules and fees change. Public documentation is not a substitute for the user's current account statement.
- The original Brazil case studies are retained as historical references in `Legacy/Brazil/`; they must not be used as Indonesia benchmarks.
