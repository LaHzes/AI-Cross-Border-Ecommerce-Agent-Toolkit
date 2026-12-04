# TASK · Keyword Classification and Title Creation · Indonesia

Create natural Bahasa Indonesia titles for Shopee Indonesia or TikTok Shop Indonesia.

## Required input

- Platform and category.
- Product name and brand authorization.
- Three keyword sets (search volume, supply/demand and growth), if available.
- `spec_table`, allowed use cases and package contents.
- Current Seller Center title limit, if the user has verified it.

## Keyword groups

| Group | Purpose | Example (illustrative) |
|---|---|---|
| Core product | What the item is | `Skuter Listrik` |
| Specification | Verified size/power/capacity | `500W`, `12Ah` |
| Audience | Who it is for | `Dewasa` |
| Function | What it actually does | `Dapat Dilipat` |
| Use case | Where/how it is used | `Mobilitas Harian` |
| Accessory | What is included | `dengan Pengisi Daya` |
| Risk | Unauthorized brand, irrelevant term, unsupported number | Any term not supported by the brief |

## Title composition

`Core product + one relevant differentiator + verified specification + intended use case`

Rules:
1. Put the core product term early, but do not claim a ranking-weight rule.
2. Use only product facts in `spec_table`.
3. Avoid repeated keywords, unrelated brands, competitor names and unsupported superlatives.
4. Do not invent a character limit. If provided, use the exact verified Seller Center limit.
5. Create three meaningfully different options (specification-led, use-case-led, feature-led).

## Output

- Keyword groups and excluded risk terms.
- Three Bahasa Indonesia title options with measured Unicode character count.
- Platform limit status: verified / not provided.
- Product-fact traceability and compliance scan.
- Handoff: final title, main selling point, keywords and claims to avoid.
