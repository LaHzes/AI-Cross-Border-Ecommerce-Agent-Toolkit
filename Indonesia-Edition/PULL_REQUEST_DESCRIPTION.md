# Pull Request: Complete Indonesia Edition under `Indonesia-Edition/`

## Purpose
Add the full Indonesia-localized toolkit as a parallel edition inside the personal fork. The original Brazil-oriented repository root and upstream source remain unchanged.

## Supported marketplaces
- Shopee Indonesia (`shopee_id`)
- TikTok Shop Indonesia / TikTok Shop by Tokopedia (`tiktok_shop_id`)

Defaults: Bahasa Indonesia for buyer-facing copy; Chinese for internal analysis; IDR / `id-ID` for currency and number formatting.

## Included
- All seven full Agent modules, including `README.md`, `SKILL.md`, system/task prompts, input/output templates, references and reusable scripts.
- Shared Indonesian number parsing and account-aware platform fee configuration.
- Synthetic Indonesian fixtures and migration regression tests.
- Platform-specific image planning, including the 1–9 image sequence.
- Historical Brazil examples, reference cards and image test assets preserved under `Legacy/Brazil/`.
- Edition README, Skill, roadmap, changelog, contribution guide and architecture/compliance documentation.

## Safety and production status
- Unknown commission, fixed fees and tax values are not silently invented.
- Shopee category commission and TikTok Shop fees must be read from the current seller account.
- Creator/Affiliate Commission remains a separate TikTok cost.
- Synthetic fixtures are for tests only, not Indonesian market evidence.
- This PR is not approved for production fee calculations or live account operation.

## Validation
Run from this directory:
```bash
python -m compileall -q Agents shared tests
python -m unittest discover -s tests -v
```
Expected regression result: 14 tests. Test fixtures are synthetic.

## Preservation
This is an additive edition under `Indonesia-Edition/`. It does not rewrite or delete Brazil files from the original repository root. Brazil reference material in this edition is explicitly archived under `Indonesia-Edition/Legacy/Brazil/`.

## Review
Keep as Draft until the full file set is pushed and reviewed. Do not merge automatically.
