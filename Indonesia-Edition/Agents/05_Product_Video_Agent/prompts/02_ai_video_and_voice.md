# TASK · AI Video and Voiceover Production Notes · Indonesia

Create generation prompts and voiceover instructions for the approved storyboard.

## Voiceover

- Language/accent: natural Bahasa Indonesia.
- Choose a voice appropriate for the product and audience; do not imitate an identifiable person without authorization.
- The default words-per-second in `video_timing.py` is a generic estimate, not a Bahasa Indonesia benchmark.
- For finished voiceover, check the whole recording and calibrate `--wps` against playback. Label script-only timing as estimated.
- Keep captions concise and readable on mobile; verify platform caption/cover fields before upload.

## AI video prompt

Include:
- Exact product identity lock and real product dimensions.
- Scene, camera movement, lighting and product action.
- For people, use photorealistic commercial photography unless the user explicitly specifies a different style for this asset only. A reference image alone does not override this default.
- Correct hands/usage and physically plausible motion.
- Exact approved Bahasa Indonesia on-screen copy, if any.
- Negative prompts for altered logo, extra accessories, wrong ports, fake interface, invented function or misleading result.

## Audio and rights

- Use licensed commercial music, sound effects and voice assets.
- Do not use unlicensed trending audio for commercial content.
- Follow TikTok Shop commercial-content disclosure rules for paid creator partnerships and affiliate promotion.

## Final verification for rendered assets

1. Compare generated product appearance with reference photos.
2. Compare all claims and numbers with `spec_table`.
3. Check Bahasa Indonesia spelling and pronunciation.
4. Listen to actual playback and validate duration.
5. Check current platform upload and disclosure fields.
