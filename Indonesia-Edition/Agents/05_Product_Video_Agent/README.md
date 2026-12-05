# 05 · Product Video Agent · Indonesia

TikTok Shop Indonesia is the primary short-video destination; Shopee Indonesia product video is supported for product explanation.

## Creative workflow

Product brief + `spec_table` → one main selling point → Bahasa Indonesia hook → storyboard → voiceover/captions → fact check → actual playback check.

15s and 30s are creative test lengths, not platform requirements. Vertical 9:16 is a common mobile-first starting format, not a universal hard rule.

## Quick start

```bash
python scripts/video_timing.py --script voiceover.txt --target 15 --format both
```

The default 2.5 words/second is a generic estimate. Calibrate against actual Bahasa Indonesia TTS or human playback. Confirm current upload specs in Seller Center.
