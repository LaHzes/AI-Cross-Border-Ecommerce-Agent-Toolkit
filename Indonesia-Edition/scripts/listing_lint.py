"""Basic listing sanity checks; does not claim platform certification."""
import argparse
import json
import re

PLATFORMS = {"shopee_id", "tiktok_shop_id"}


def inspect_title(title, platform, limit=None):
    if platform not in PLATFORMS:
        raise ValueError("unsupported platform key")
    issues = []
    if not title.strip():
        issues.append("empty_title")
    if re.search(r"(https?://|www\.|wa\.me|whatsapp)", title, re.I):
        issues.append("off_platform_contact_or_link")
    if re.search(r"(.)\1{5,}", title):
        issues.append("repeated_character_spam")
    if limit is not None and len(title) > limit:
        issues.append("title_exceeds_user_supplied_limit")
    return {"platform": platform, "characters": len(title), "issues": issues,
            "platform_limit_verified": limit is not None}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("title")
    p.add_argument("--platform", choices=sorted(PLATFORMS), required=True)
    p.add_argument("--limit", type=int)
    a = p.parse_args()
    print(json.dumps(inspect_title(a.title, a.platform, a.limit), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
