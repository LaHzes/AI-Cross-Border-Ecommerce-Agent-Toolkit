#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generic image-quality inspection for Shopee Indonesia and TikTok Shop Indonesia.

No platform-specific pixel, aspect-ratio, file-size or white-background limits
are hard-coded. Supply verified Seller Center limits with CLI flags when needed.
This tool measures image properties; it does not certify marketplace compliance.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

try:
    from PIL import Image, ImageChops
except ImportError:
    sys.exit("Pillow is required: pip install pillow")

PLATFORMS = {
    "shopee_id": "Shopee Indonesia",
    "tiktok_shop_id": "TikTok Shop Indonesia",
}


def _min_channel(img):
    red, green, blue = img.convert("RGB").split()
    return ImageChops.darker(ImageChops.darker(red, green), blue)


def _near_white_ratio(channel_img, tolerance):
    histogram = channel_img.histogram()
    total = sum(histogram)
    return sum(histogram[256 - tolerance:]) / total if total else 0.0


def analyse(img, tolerance=3, product_threshold=12, band_pct=0.02):
    width, height = img.size
    channel = _min_channel(img)
    histogram = channel.histogram()
    total = width * height
    lut = [255 if value < 255 - product_threshold else 0 for value in range(256)]
    bbox = channel.point(lut).getbbox()
    if bbox is None:
        return {"width": width, "height": height, "coverage": 0.0,
                "bbox": None, "white_background": 1.0, "background_uniformity": 1.0}

    x0, y0, x1, y1 = bbox
    box_width, box_height = x1 - x0 + 1, y1 - y0 + 1
    coverage = max(box_width / width, box_height / height)
    band = max(2, round(min(width, height) * band_pct))
    strips = [img.crop((0, 0, width, band)), img.crop((0, height - band, width, height)),
              img.crop((0, 0, band, height)), img.crop((width - band, 0, width, height))]
    white_ratio = sum(_near_white_ratio(_min_channel(strip), tolerance) for strip in strips) / len(strips)
    uniformity = []
    for strip in strips:
        quantized = strip.convert("RGB").quantize(colors=8)
        colors = quantized.getcolors(maxcolors=256) or []
        count = sum(number for number, _ in colors)
        uniformity.append(max((number for number, _ in colors), default=0) / count if count else 0.0)
    background_pixels = total - sum(histogram[:256 - product_threshold])
    exact_white = histogram[255] / background_pixels if background_pixels else 0.0
    return {"width": width, "height": height, "coverage": round(coverage, 4),
            "bbox": list(bbox), "white_background": round(white_ratio, 4),
            "exact_white_background": round(exact_white, 4),
            "background_uniformity": round(sum(uniformity) / len(uniformity), 4)}


def check(img, path, platform, args):
    metrics = analyse(img, tolerance=args.tolerance)
    checks = []

    def add(level, name, detail):
        checks.append((level, name, detail))

    short_side = min(metrics["width"], metrics["height"])
    if args.min_px is None:
        add("INFO", "minimum_size", "No minimum pixel threshold configured; verify current Seller Center requirements.")
    elif short_side < args.min_px:
        add("FAIL", "minimum_size", f"Short side {short_side}px < configured minimum {args.min_px}px")
    else:
        add("PASS", "minimum_size", f"Short side {short_side}px ≥ configured minimum {args.min_px}px")

    if args.recommended_px is not None:
        add("PASS" if short_side >= args.recommended_px else "WARN", "recommended_size",
            f"Short side {short_side}px; recommendation {args.recommended_px}px")

    ratio = metrics["width"] / metrics["height"] if metrics["height"] else 0
    if abs(ratio - 1) > 0.01:
        add("WARN", "aspect_ratio", f"Image is {metrics['width']}×{metrics['height']} (ratio {ratio:.3f}); verify current slot requirements.")
    else:
        add("INFO", "aspect_ratio", "Near-square image (1:1); not treated as a platform requirement.")

    if args.cover_min is None:
        add("INFO", "product_coverage", f"Measured subject coverage {metrics['coverage']:.1%}; no platform threshold configured.")
    elif metrics["coverage"] < args.cover_min:
        add("FAIL", "product_coverage", f"Subject coverage {metrics['coverage']:.1%} < configured minimum {args.cover_min:.1%}")
    elif args.cover_lo is not None and args.cover_hi is not None and not (args.cover_lo <= metrics["coverage"] <= args.cover_hi):
        add("WARN", "product_coverage", f"Subject coverage {metrics['coverage']:.1%} outside configured range {args.cover_lo:.1%}–{args.cover_hi:.1%}")
    else:
        add("PASS", "product_coverage", f"Subject coverage {metrics['coverage']:.1%}")

    add("INFO", "background", f"Near-white edge ratio {metrics['white_background']:.1%}; white background is not assumed mandatory.")
    add("INFO", "background_uniformity", f"Edge-band background uniformity {metrics['background_uniformity']:.1%}.")

    size_mb = os.path.getsize(path) / 1048576
    if args.max_mb is None:
        add("INFO", "file_size", f"File size {size_mb:.2f} MB; no platform limit configured.")
    elif size_mb > args.max_mb:
        add("FAIL", "file_size", f"{size_mb:.2f} MB > configured maximum {args.max_mb:.2f} MB")
    else:
        add("PASS", "file_size", f"{size_mb:.2f} MB ≤ configured maximum {args.max_mb:.2f} MB")

    add("MANUAL", "content_accuracy", "Confirm image depicts the actual item, correct variant, included accessories and accurate claims.")
    add("MANUAL", "platform_policy", "Check current category-specific image, text, watermark and prohibited-content rules in Seller Center.")
    ok = not any(level == "FAIL" for level, _, _ in checks)
    return {"platform": platform, "platform_label": PLATFORMS[platform],
            "configured_limits": {"min_px": args.min_px, "recommended_px": args.recommended_px,
                                  "max_mb": args.max_mb, "cover_min": args.cover_min,
                                  "cover_lo": args.cover_lo, "cover_hi": args.cover_hi},
            "ok": ok, "metrics": metrics, "checks": checks,
            "certification": False}


def main():
    parser = argparse.ArgumentParser(description="Image quality inspection (not a platform compliance certification)")
    parser.add_argument("image")
    parser.add_argument("--platform", required=True, choices=list(PLATFORMS))
    parser.add_argument("--tolerance", type=int, default=3)
    parser.add_argument("--min-px", type=int, help="Verified current minimum short-side pixels")
    parser.add_argument("--recommended-px", type=int, help="Optional recommended short-side pixels")
    parser.add_argument("--max-mb", type=float, help="Verified current maximum file size in MB")
    parser.add_argument("--cover-min", type=float, help="Optional minimum subject coverage, 0–1")
    parser.add_argument("--cover-lo", type=float, help="Optional lower edge of preferred coverage range, 0–1")
    parser.add_argument("--cover-hi", type=float, help="Optional upper edge of preferred coverage range, 0–1")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if not os.path.isfile(args.image):
        sys.exit(f"[ERROR] File not found: {args.image}")
    if args.tolerance < 1 or args.tolerance > 255:
        sys.exit("[INPUT_INVALID] --tolerance must be between 1 and 255")
    for field in ("min_px", "recommended_px", "max_mb"):
        value = getattr(args, field)
        if value is not None and value <= 0:
            sys.exit(f"[INPUT_INVALID] --{field.replace('_', '-')} must be greater than 0")
    for field in ("cover_min", "cover_lo", "cover_hi"):
        value = getattr(args, field)
        if value is not None and not 0 <= value <= 1:
            sys.exit(f"[INPUT_INVALID] --{field.replace('_', '-')} must be between 0 and 1")
    if args.cover_lo is not None and args.cover_hi is not None and args.cover_lo > args.cover_hi:
        sys.exit("[INPUT_INVALID] --cover-lo cannot exceed --cover-hi")

    try:
        with Image.open(args.image) as image:
            report = check(image, args.image, args.platform, args)
    except OSError as exc:
        sys.exit(f"[ERROR] Cannot open image: {exc}")

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"\n{report['platform_label']} | {report['metrics']['width']}×{report['metrics']['height']} | {'PASS' if report['ok'] else 'FAIL'}")
        for level, name, detail in report["checks"]:
            print(f"[{level}] {name}: {detail}")
        print("[NOTE] This report is an image inspection, not a platform compliance certification.")
    sys.exit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
