# SOP Gap Register · Indonesia Edition

This register records deliberate exclusions and open items for the Indonesia edition. The original Brazil SOP is retained as a historical source; its market-specific rules are not imported as Indonesia policy.

| Area | Excluded or not hard-coded | Reason | Safe handling |
|---|---|---|---|
| Platform fee presets | No universal Shopee or TikTok Shop commission default | Fees depend on category, seller status, account and programs | Require current Seller Center inputs |
| Tax | No universal Indonesian tax rate | Depends on seller entity, product and transaction | Require seller/accounting confirmation |
| Listing limits | No fixed title character limit | Category/account fields may change | Verify current Seller Center field; pass `--limit` explicitly |
| Image rules | No assumed 9-slot count, pixel threshold, file-size cap or white-background mandate | Rules vary by platform/category and change | Inspect image quality; enforce only verified thresholds |
| Video rules | No assumed mandatory duration/aspect ratio | Upload fields and ad placements differ | Use 15s/30s as creative tests, then verify current fields |
| Ad operations | No automatic budget, bid, pause or schedule changes | Account actions require human review and current performance data | Output a P0/P1/P2 action plan only |
| Category permits | No universal SNI/BPOM/halal requirement | Applicability is category-specific | Check the relevant authority and platform policy |
| Grey-hat growth | No fake orders, fake reviews, review manipulation or malicious competitor reporting | Misleading and unsafe | Use authentic feedback and evidence-based optimisation |
| Product claims | No unverified superiority, medical, safety, waterproof or durability claims | Risk of misleading buyers | Require product evidence and test conditions |
| Buyer data | No storage or display of personally identifying review/order details | Privacy and data minimisation | Redact before analysis |

## Migration status

- The active platform set is limited to Shopee Indonesia and TikTok Shop Indonesia.
- Historical Brazil examples and platform references are archived in `Legacy/Brazil/`.
- The IDR parser and fee calculators require explicit account-specific fee/tax inputs.
- Dynamic platform limits remain configurable rather than guessed.
