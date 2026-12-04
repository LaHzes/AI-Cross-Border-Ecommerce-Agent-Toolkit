"""Aggregate anonymized ratings and Indonesian review rows."""
import argparse
import csv
import json
from collections import Counter


def summarize(rows):
    ratings = Counter()
    total = 0
    negative = 0
    for row in rows:
        try:
            rating = int(float(row.get("rating", "")))
        except (TypeError, ValueError):
            continue
        total += 1
        ratings[str(rating)] += 1
        if rating <= 2:
            negative += 1
    return {"total": total, "ratings": dict(sorted(ratings.items())),
            "negative_count": negative,
            "negative_share_pct": None if total == 0 else round(negative / total * 100, 2)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("reviews_csv")
    a = p.parse_args()
    with open(a.reviews_csv, newline="", encoding="utf-8-sig") as f:
        result = summarize(list(csv.DictReader(f)))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
