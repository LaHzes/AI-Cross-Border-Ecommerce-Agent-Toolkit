"""Ad report calculations using explicitly attributed GMV and IDR spend."""
import argparse
import csv
import json


def summarize(spend, attributed_gmv, orders=0, clicks=0, impressions=0):
    if spend < 0 or attributed_gmv < 0:
        raise ValueError("spend and attributed GMV must be non-negative")
    return {
        "currency": "IDR",
        "spend_idr": spend,
        "attributed_gmv_idr": attributed_gmv,
        "roas": None if spend == 0 else round(attributed_gmv / spend, 4),
        "orders": orders,
        "clicks": clicks,
        "impressions": impressions,
        "ctr_pct": None if impressions == 0 else round(clicks / impressions * 100, 4),
        "cpc_idr": None if clicks == 0 else round(spend / clicks, 2),
        "cvr_pct": None if clicks == 0 else round(orders / clicks * 100, 4),
        "note": "ROAS is attributed GMV divided by ad spend, not net profit."
    }


def read_report(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError("report is empty")
    row = rows[0]
    required = {"spend", "attributed_gmv"}
    if not required.issubset(row):
        raise ValueError("required columns: spend, attributed_gmv")
    return summarize(float(row["spend"]), float(row["attributed_gmv"]),
                     int(row.get("orders") or 0), int(row.get("clicks") or 0),
                     int(row.get("impressions") or 0))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("report_csv")
    a = p.parse_args()
    print(json.dumps(read_report(a.report_csv), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
