# TASK · Listing Compliance Scan · Indonesia

Use this prompt independently or after Listing generation. It can scan a title, description, image text, video captions or a complete listing pack.

## Required input

| Field | Description |
|---|---|
| `scan_target` | Text to inspect (title, description, image copy, captions or full pack) |
| `platform` | `shopee_id` or `tiktok_shop_id` |
| `spec_table` | Single source of product facts |
| `brand_authorization` | Authorized brands/models, if any |
| `usage_scope[]` | Verified use cases |
| `package_contents[]` | Actual included items and exclusions |
| `mode` | `in_flow` (return a minimal safe rewrite) or `audit_only` |

## Scan rules

| Rule | What to check | Action |
|---|---|---|
| R1 Absolute claims | `terbaik`, `termurah`, `paling cepat`, `100% aman`, `sempurna`, `dijamin` and similar unsupported superlatives | Replace with a measurable, evidenced statement or remove |
| R2 Brand/IP | Brand/model names without authorization or compatibility evidence; implied official affiliation | Remove or state compatibility only when verified and allowed |
| R3 Specification mismatch | Every number/unit, performance, capacity, dimensions and compatibility against `spec_table` | Remove unsupported values or correct to the source value; log `[PARAM_DROPPED]` / `[PARAM_FIXED]` |
| R4 Promotion in product copy | False urgency, unsupported discount, misleading “gratis ongkir” or promotional terms outside the platform's permitted fields | Move to the appropriate platform promotion field only when currently allowed; otherwise remove |
| R5 Sensitive claims | Medical/health claims (`menyembuhkan`, `mencegah penyakit`), absolute safety promises (`100% aman`) and guaranteed financial results (`pasti untung`) | Remove or replace with approved, evidenced wording; regulated claims require category-specific review |
| R6 Usage scope | Use cases outside `usage_scope` or performance beyond documented limits | Remove the unsupported scenario or state the exact limitation |
| R7 Fake proof | Invented SNI/BPOM/halal or other certification, fake sales/reviews, fake official-store status or unauthorized endorsements | Remove and log `[FAKE_PROOF_REMOVED]`; only show valid documents/status for the exact product/account |

These are risk-screening rules, not a substitute for the latest platform policy or Indonesian legal review. Certification requirements are category-specific.

## Output

1. Scan summary with every rule and hit count (including zero).
2. Evidence table: rule, location, exact source text, issue and minimal correction.
3. Complete rewritten text in `in_flow` mode; no rewrite in `audit_only` mode.
4. `forbidden_words[]` for downstream checks.
5. Publish-blocking items and missing evidence.

## Severity

- High: unauthorized brand/IP, incorrect specifications, fake proof or restricted product documentation gaps.
- Medium: unsupported absolute claims, misleading promotion and usage-scope overreach.
- Context-dependent: medical, safety or financial claims; escalate when regulated.

## Boundaries

1. Report only issues supported by visible text or supplied evidence.
2. Make the smallest possible edit; do not rewrite unrelated copy.
3. Re-scan the rewritten version.
4. Do not label a listing “approved” solely because this prompt found no issue; current Seller Center review remains necessary.
