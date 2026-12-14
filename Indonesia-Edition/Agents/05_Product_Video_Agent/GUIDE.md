## Platform focus

- **TikTok Shop Indonesia:** primary short-video channel. Build mobile-first creative around one verified product benefit, a clear demonstration and a natural Bahasa Indonesia voiceover/caption.
- **Shopee Indonesia:** product video should clarify product appearance, real use, dimensions, operation, variant differences and package contents.

15s/30s are creative test lengths, not claims about mandatory platform durations. A vertical 9:16 frame is a common creative starting point, not a hard requirement unless Seller Center says so.

## Checks by deliverable

For a draft, focus the hook, shots, Indonesian copy and captions on one verified benefit. Check claims against the brief and `spec_table`. Use review evidence when available. Label timing estimates. For completed audio or video verify playback, timing, rights and disclosure. Flag unverified upload rules for the user. Do not publish.

## Deliverables

1. Video objective and target buyer.
2. 15s/30s creative versions where useful.
3. Shot list with timing, action, camera, on-screen text and voiceover.
4. Natural Bahasa Indonesia voiceover and caption copy.
5. AI video prompts with product identity lock.
6. Fact/compliance checklist and commercial disclosure reminder for creator partnerships.

## Timing script

```bash
python scripts/video_timing.py --script voiceover.txt --target 15 --format both
```

Treat 2.5 words/second as a draft estimate only. Calibrate `--wps` with the actual TTS or human voiceover for final timing.

## Compliance

Do not fake demonstrations, before/after results, reviews, creator endorsements or product performance. Use licensed music, voice and image assets. Follow TikTok Shop commercial-content disclosure requirements when applicable.
