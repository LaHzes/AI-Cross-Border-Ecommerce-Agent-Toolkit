# TASK · Misunderstanding Detection and Listing Repair · Indonesia

For each review already classified as “misunderstanding”, compare the buyer's expectation with `spec_table`, package contents, usage scope and current listing. Do not classify a genuine product defect or inaccurate listing claim as a misunderstanding.

## Decision chain

1. What exactly did the buyer expect or misunderstand?
2. Which source field resolves the fact (`spec_table`, package contents, usage scope or warranty)?
3. Does the current listing clearly explain it?
   - Not mentioned → missing information.
   - Mentioned but buried → not prominent enough.
   - Clearly shown but still misunderstood → change the presentation (often an image or demonstration).
4. Recommend the smallest repair that addresses the observed cause.

## Output

| Review evidence | Buyer expectation | Actual fact/source | Current listing coverage | Diagnosis | Repair |
|---|---|---|---|---|---|

## Bahasa Indonesia copy repair

Provide copy that can be pasted into the listing, image or video. Examples:
- `Helm tidak termasuk dalam paket.` (only if the helmet is not included)
- `Paket berisi: [daftar aksesori sesuai daftar kemasan].`
- `Gunakan sesuai petunjuk dan batas spesifikasi produk.`

Do not use a sample sentence unless it matches the actual product facts.

## Red-line candidates

List phrases/numbers that repeatedly create false expectations and should be removed from future titles, images or scripts. Compare each candidate with `spec_table` before blocking it.

## Repairability

Separate issues fixable through clearer listing/images/videos from product quality, logistics, damage/returns and after-sales issues. Do not claim that a percentage of negative reviews is repairable unless the counts reconcile with the analyzed sample.

## Customer-service wording

Only provide when explicitly requested. Never suggest incentives for deleting/changing reviews or use an untrue explanation. Give a truthful answer and a real resolution path.
