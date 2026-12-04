#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Title quality checks for Shopee Indonesia and TikTok Shop Indonesia.

Platform title limits are intentionally not hard-coded because the current
Seller Center field limits may vary by category and change over time. Pass
--limit only after checking the exact field in the seller account.
"""
from __future__ import annotations

import argparse
import json
import re
import sys

PLATFORMS = {
    "shopee_id": {"label": "Shopee Indonesia", "locale": "id-ID"},
    "tiktok_shop_id": {"label": "TikTok Shop Indonesia", "locale": "id-ID"},
}

PROMO_WORDS = [
    "gratis ongkir", "diskon", "promo", "promosi", "termurah", "terbaik",
    "garansi uang kembali", "pasti sembuh", "100% aman", "free shipping", "sale",
]
EMOJI_RE = re.compile("[\\U0001F000-\\U0001FAFF\\U00002600-\\U000027BF]")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def analyse(title: str, platform: str, args) -> dict:
    text = title.strip()
    checks = []
    length = len(text)
    label = PLATFORMS[platform]["label"]

    if args.limit is None:
        checks.append(("INFO", "length", "Platform/category title limit not configured; verify Seller Center and pass --limit to enforce it."))
    elif length > args.limit:
        checks.append(("FAIL", "length", f"{length} characters > configured limit {args.limit}"))
    else:
        checks.append(("PASS", "length", f"{length}/{args.limit} characters"))

    if args.first_n:
        checks.append(("INFO", "opening", f"First {args.first_n} characters: {text[:args.first_n]!r}; confirm the main product keyword is clear."))

    forbidden = [w.strip() for w in (args.forbidden or "").split(",") if w.strip()]
    if args.forbidden_file:
        try:
            with open(args.forbidden_file, encoding="utf-8") as forbidden_file:
                forbidden.extend(line.strip() for line in forbidden_file if line.strip())
        except OSError as exc:
            checks.append(("WARN", "forbidden", f"Cannot read forbidden-word file: {exc}"))
    hits = [word for word in forbidden if word.lower() in text.lower()]
    if hits:
        checks.append(("FAIL", "forbidden", "Forbidden terms found: " + ", ".join(hits)))
    elif forbidden:
        checks.append(("PASS", "forbidden", f"No hits in {len(forbidden)} configured terms"))

    if args.keywords:
        keywords = [word.strip() for word in args.keywords.split(",") if word.strip()]
        missing = [word for word in keywords if word.lower() not in text.lower()]
        checks.append(("WARN" if missing else "PASS", "keywords",
                       "Missing relevant keywords: " + ", ".join(missing) if missing else f"All {len(keywords)} configured keywords found"))

    if EMOJI_RE.search(text):
        checks.append(("WARN", "emoji", "Emoji/special pictographs found; verify current platform title policy and readability."))

    repeated = [word for word in set(re.findall(r"[A-Za-zÀ-ÿ0-9]+", text.lower()))
                if len(word) > 2 and len(re.findall(rf"\b{re.escape(word)}\b", text.lower())) >= 3]
    if repeated:
        checks.append(("WARN", "keyword_stuffing", "Repeated terms may look like spam: " + ", ".join(sorted(repeated))))

    promos = [word for word in PROMO_WORDS if word in text.lower()]
    if promos:
        checks.append(("WARN", "promotional_claims", "Review promotional/absolute claims for accuracy and platform policy: " + ", ".join(promos)))

    if CJK_RE.search(text):
        checks.append(("FAIL" if platform == "shopee_id" else "WARN", "language", "Chinese characters detected; Shopee Indonesia product information should use Bahasa Indonesia or English."))

    ok = not any(level == "FAIL" for level, _, _ in checks)
    return {"platform": platform, "platform_label": label, "characters": length,
            "configured_limit": args.limit, "ok": ok, "checks": checks}


def main():
    parser = argparse.ArgumentParser(description="Indonesia marketplace title quality checks")
    parser.add_argument("title", nargs="?", help="Title text; or use --file")
    parser.add_argument("--file", help="One title per line")
    parser.add_argument("--platform", required=True, choices=list(PLATFORMS))
    parser.add_argument("--limit", type=int, help="Verified current Seller Center character limit")
    parser.add_argument("--first-n", type=int, help="Optional opening segment to inspect")
    parser.add_argument("--forbidden", help="Comma-separated forbidden terms")
    parser.add_argument("--forbidden-file", help="One forbidden term per line")
    parser.add_argument("--keywords", help="Comma-separated relevant product keywords")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    if args.limit is not None and args.limit <= 0:
        sys.exit("[INPUT_INVALID] --limit must be greater than 0")
    titles = []
    if args.file:
        try:
            titles = [line.strip() for line in open(args.file, encoding="utf-8") if line.strip()]
        except OSError as exc:
            sys.exit(f"[ERROR] Cannot read title file: {exc}")
    elif args.title:
        titles = [args.title]
    else:
        sys.exit("[INPUT_MISSING] Provide title text or --file")

    reports = [analyse(title, args.platform, args) for title in titles]
    success = all(report["ok"] for report in reports)
    if args.json:
        print(json.dumps(reports if len(reports) > 1 else reports[0], ensure_ascii=False, indent=2))
    else:
        for report in reports:
            print(f"\n{report['platform_label']} | {report['characters']} chars | {'PASS' if report['ok'] else 'FAIL'}")
            for level, name, detail in report["checks"]:
                print(f"  [{level}] {name}: {detail}")
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
