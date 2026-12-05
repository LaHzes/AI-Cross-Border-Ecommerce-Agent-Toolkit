---
name: indonesia-product-video
description: Create Bahasa Indonesia short-form product videos for TikTok Shop Indonesia and product videos for Shopee Indonesia, including hooks, storyboards, voiceover, captions and product-fact checks.
metadata:
  version: 0.5.0
  market: Indonesia
  platforms: shopee_id, tiktok_shop_id
  locale: id-ID
---

# 05 · Product Video Agent

## Platform focus

- **TikTok Shop Indonesia:** primary short-video channel. Build mobile-first creative around one verified product benefit, a clear demonstration and a natural Bahasa Indonesia voiceover/caption.
- **Shopee Indonesia:** product video should clarify product appearance, real use, dimensions, operation, variant differences and package contents.

15s/30s are creative test lengths, not claims about mandatory platform durations. A vertical 9:16 frame is a common creative starting point, not a hard requirement unless Seller Center says so.

## Workflow

Product brief + `spec_table` + review insights → choose one main selling point → write hook → storyboard → Bahasa Indonesia voiceover and captions → check facts → estimate duration → listen to actual TTS/human voiceover → publish only after current platform checks.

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

The default 2.5 words/second is a generic starting estimate, not a Bahasa Indonesia benchmark. Calibrate `--wps` against the actual voice/TTS and use actual playback before delivery.

## Compliance

Do not fake demonstrations, before/after results, reviews, creator endorsements or product performance. Use licensed music, voice and image assets. Follow TikTok Shop commercial-content disclosure requirements when applicable.
