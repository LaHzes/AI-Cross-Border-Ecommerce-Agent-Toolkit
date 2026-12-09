#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IDR advertising decision arithmetic for Shopee Indonesia and TikTok Shop Indonesia.

The script analyses exported campaign data and emits P0/P1/P2 suggestions only.
It never logs into Seller Center or changes campaigns. Missing platform fees are
reported as input errors rather than silently defaulting to Brazil assumptions.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "shared"))
from locale_numbers import parse_localized_number  # noqa: E402

PLATFORM_FEES = (Path(__file__).resolve().parents[2] /
                 "02_Product_Strategy_Agent" / "scripts" / "platform_fees.json")
PLATFORM_KEYS = ("shopee_id", "tiktok_shop_id")

COLUMN_MAP = {
    "name": ["广告名称", "广告组", "计划名称", "campaign", "name", "ad_group", "nama iklan", "grup iklan"],
    "impressions": ["曝光量", "曝光", "展示量", "impressions", "imps", "tayangan"],
    "clicks": ["点击量", "点击数", "点击", "clicks", "cliques", "klik"],
    "spend": ["花费", "消耗", "花费金额", "spend", "cost", "biaya", "pengeluaran"],
    "orders": ["订单数", "订单", "成交订单", "orders", "conversions", "pesanan", "konversi"],
    "gmv": ["销售额", "成交金额", "广告销售额", "gmv", "sales", "receita", "omzet"],
}


def parse_idr(value: str) -> float:
    parsed = parse_localized_number(value, locale="id-ID", default=None)
    if parsed is None:
        raise argparse.ArgumentTypeError(f"Invalid IDR number: {value!r}")
    return float(parsed)


def fmt_idr(value: float | int | None) -> str:
    if value is None:
        return "—"
    return "Rp " + f"{float(value):,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


def _load_platforms():
    try:
        return json.loads(PLATFORM_FEES.read_text(encoding="utf-8"))
    except OSError as exc:
        sys.exit(f"[ERROR] Cannot read platform fee config: {exc}")


def _resolve_fees(args):
    preset = None
    platform = getattr(args, "platform", None)
    if platform:
        if platform not in PLATFORM_KEYS:
            sys.exit(f"[INPUT_MISSING] Unknown platform {platform!r}. Supported: {', '.join(PLATFORM_KEYS)}")
        preset = _load_platforms().get(platform)

    def required(flag, key):
        value = getattr(args, flag, None)
        if value is not None:
            return float(value)
        configured = (preset or {}).get(key)
        if configured is not None:
            return float(configured)
        raise SystemExit(f"[INPUT_MISSING] {key} is not configured. Supply --{flag.replace('_', '-') } from Seller Center.")

    def optional(flag, key, default=0.0):
        value = getattr(args, flag, None)
        if value is not None:
            return float(value)
        configured = (preset or {}).get(key)
        return float(configured) if configured is not None else default

    commission = required("commission", "commission_pct")
    tax = required("tax", "tax_pct")
    fixed_order = getattr(args, "fixed_fee", None)
    if fixed_order is None:
        fixed_order = (preset or {}).get("fixed_fee")
    if fixed_order is None:
        raise SystemExit("[INPUT_MISSING] fixed_fee is not configured. Supply --fixed-fee from Seller Center (use 0 only when confirmed).")
    units = float(getattr(args, "units_per_order", 1) or 1)
    if units <= 0:
        raise SystemExit("[INPUT_INVALID] --units-per-order must be greater than 0")
    for key, value in (("commission", commission), ("tax", tax),
                       ("return", optional("return_rate", "return_pct")),
                       ("extra", optional("extra_pct", "extra_pct")),
                       ("creator_commission", optional("creator_commission", "creator_commission_pct"))):
        if not 0 <= value <= 100:
            raise SystemExit(f"[INPUT_INVALID] {key} percentage must be between 0 and 100")
    if float(fixed_order) < 0:
        raise SystemExit("[INPUT_INVALID] fixed_fee cannot be negative")
    return {
        "commission": commission,
        "return": optional("return_rate", "return_pct"),
        "tax": tax,
        "extra": optional("extra_pct", "extra_pct"),
        "creator": optional("creator_commission", "creator_commission_pct"),
        "fixed_order": float(fixed_order),
        "fixed_unit": float(fixed_order) / units,
        "label": (preset or {}).get("label", platform or "Custom"),
        "currency": (preset or {}).get("currency_symbol", "Rp"),
        "preset": preset or {},
    }


def _num(value, default=0.0, kind="dec"):
    parsed = parse_localized_number(value, locale="id-ID", default=None, kind="int" if kind == "int" else "decimal")
    return default if parsed is None else parsed


def _pick(header, kind):
    lowered = [h.strip().lower() for h in header]
    for candidate in COLUMN_MAP[kind]:
        if candidate.lower() in lowered:
            return header[lowered.index(candidate.lower())]
    return None


def cost_model(args):
    fees = _resolve_fees(args)
    price = args.price
    pct = fees["commission"] + fees["return"] + fees["tax"] + fees["extra"] + fees["creator"]
    contribution = (price - args.product_cost - args.first_leg - args.shipping
                    - price * pct / 100 - fees["fixed_unit"])
    break_even_acos = contribution / price if price else 0
    return {
        "price_idr": price, "platform": fees["label"], "currency": "IDR",
        "commission_pct_applied": fees["commission"], "creator_commission_pct_applied": fees["creator"],
        "fixed_fee_order_idr": round(fees["fixed_order"], 2),
        "fixed_fee_per_unit_idr": round(fees["fixed_unit"], 2),
        "return_pct_applied": fees["return"], "tax_pct_applied": fees["tax"],
        "extra_pct_applied": fees["extra"],
        "pre_ad_contribution_idr": round(contribution, 2),
        "break_even_acos": round(break_even_acos, 4),
        "break_even_roas": round(1 / break_even_acos, 2) if break_even_acos > 0 else None,
        "fee_warnings": _fee_warnings(fees),
    }


def _fee_warnings(fees):
    warnings = []
    if fees["fixed_order"] > 0 and fees["fixed_unit"] == fees["fixed_order"]:
        warnings.append("Fixed order fee is allocated to one unit; set --units-per-order if the same SKU is usually ordered in multiples.")
    if fees["return"] == 0:
        warnings.append("Return/refund reserve is 0%; include it with --return if needed.")
    if fees["extra"] == 0:
        warnings.append("No additional platform/program fee is included; verify opt-in services in Seller Center.")
    if fees["creator"] == 0 and "TikTok" in fees["label"]:
        warnings.append("Creator/Affiliate commission is 0%; include --creator-commission when applicable.")
    return warnings


def _grade(row, model, args, break_even_roas, target_roas):
    actions = []
    impressions, clicks = row["impressions"], row["clicks"]
    spend, orders = row["spend"], row["orders"]
    gmv = row["gmv"]
    ctr = clicks / impressions if impressions else 0
    cvr = orders / clicks if clicks else 0
    cpc = spend / clicks if clicks else 0
    roas = gmv / spend if spend else None
    affordable_cpc = (model["price_idr"] * cvr * (args.target_acos / 100)
                      if cvr and args.target_acos is not None else None)
    metrics = dict(ctr=ctr, cvr=cvr, cpc=cpc, roas=roas,
                   affordable_cpc=affordable_cpc, gmv=gmv)

    if args.min_impressions and impressions < args.min_impressions:
        return "INFO", [f"Impressions {impressions:,.0f} < configured minimum {args.min_impressions:,}; insufficient data, do not change yet"], metrics
    if not spend:
        return "INFO", ["No spend; no campaign action"], metrics
    if break_even_roas is None:
        return "P0", ["Pre-ad contribution is zero or negative; do not scale paid traffic. Revisit product cost, actual fees, tax, price and fulfilment first."], metrics

    if args.ctr_warning is not None and ctr < args.ctr_warning / 100:
        actions.append(f"CTR {ctr:.2%} below your configured warning threshold {args.ctr_warning:.2f}%; review creative/thumbnail/audience")
    if args.cvr_warning is not None and cvr < args.cvr_warning / 100:
        actions.append(f"CVR {cvr:.2%} below your configured warning threshold {args.cvr_warning:.2f}%; review listing, offer and product fit")

    if orders == 0 and args.min_clicks_zero_order and clicks >= args.min_clicks_zero_order:
        actions.append(f"{clicks:,.0f} clicks with zero orders; review listing, price, delivery and reviews")
        if affordable_cpc is not None:
            actions.append(f"Configured affordable CPC estimate: {fmt_idr(affordable_cpc)} (current {fmt_idr(cpc)})")
        return "P0", actions or ["Zero orders after the configured click threshold; review the funnel before spending more"], metrics

    if roas is None:
        return "INFO", ["No spend data"], metrics
    if roas < break_even_roas:
        actions.append(f"ROAS {roas:.2f} below break-even {break_even_roas:.2f}; paid traffic is below the modeled contribution line")
        actions.append("Review cost/fee inputs and the weakest funnel stage before changing spend")
        grade = "P1"
    elif target_roas is not None and roas >= target_roas:
        actions.append(f"ROAS {roas:.2f} ≥ your configured target {target_roas:.2f}; controlled scale candidate")
        actions.append("Any budget increase requires human approval and a stable retest window")
        grade = "P2"
    elif target_roas is not None:
        actions.append(f"ROAS {roas:.2f} is above break-even but below your configured target {target_roas:.2f}; hold and improve contribution")
        grade = "P1"
    else:
        actions.append(f"ROAS {roas:.2f} is above break-even {break_even_roas:.2f}; no target ROAS supplied, so do not label it a scale candidate")
        grade = "P1"

    if not actions:
        actions.append("No configured CTR/CVR warning threshold was crossed")
    actions.append("Do not change multiple major variables in the same test window")
    return grade, actions, metrics


def cmd_calc(args):
    if args.price <= 0 or args.product_cost < 0 or args.shipping < 0 or args.first_leg < 0:
        raise SystemExit("[INPUT_INVALID] price must be > 0 and costs must be >= 0")
    model = cost_model(args)
    out = dict(mode="calc", **model)
    if args.target_acos:
        target_acos = args.target_acos / 100
        out["target_acos"] = args.target_acos
        out["target_roas"] = round(1 / target_acos, 2)
        if args.cvr:
            out["affordable_cpc_idr"] = round(model["price_idr"] * (args.cvr / 100) * target_acos, 2)
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if not args.json:
        print(f"\nBreak-even ROAS: {model['break_even_roas']} | Pre-ad contribution: {fmt_idr(model['pre_ad_contribution_idr'])}")
        for warning in model["fee_warnings"]:
            print(f"[WARN] {warning}")
    return 0


def cmd_diagnose(args):
    if args.price <= 0 or args.product_cost < 0 or args.shipping < 0 or args.first_leg < 0:
        raise SystemExit("[INPUT_INVALID] price must be > 0 and costs must be >= 0")
    model = cost_model(args)
    break_even_roas = model["break_even_roas"]
    target_roas = 1 / (args.target_acos / 100) if args.target_acos is not None else None
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    except OSError as exc:
        sys.exit(f"[ERROR] Cannot read CSV: {exc}")
    if not rows:
        sys.exit("[ERROR] CSV contains no data rows")

    headers = list(rows[0].keys())
    columns = {key: _pick(headers, key) for key in COLUMN_MAP}
    missing = [key for key, value in columns.items() if value is None]
    if missing:
        sys.exit(f"[ERROR] Cannot identify required columns: {missing}")

    results = []
    totals = dict(spend=0.0, gmv=0.0, orders=0.0, clicks=0.0, impressions=0.0)
    for source in rows:
        row = {
            "name": (source.get(columns["name"]) or "?").strip(),
            "impressions": _num(source.get(columns["impressions"]), kind="int"),
            "clicks": _num(source.get(columns["clicks"]), kind="int"),
            "spend": _num(source.get(columns["spend"])),
            "orders": _num(source.get(columns["orders"]), kind="int"),
            "gmv": _num(source.get(columns["gmv"]), default=None),
        }
        if row["gmv"] is None:
            sys.exit(f"[INPUT_MISSING] Campaign {row['name']!r} has no attributed GMV value; refusing to estimate it from orders × price.")
        grade, actions, metrics = _grade(row, model, args, break_even_roas, target_roas)
        results.append({"campaign": row["name"], "grade": grade,
                        "impressions": row["impressions"], "clicks": row["clicks"],
                        "spend_idr": round(row["spend"], 2), "orders": row["orders"],
                        **{key: round(value, 4) if isinstance(value, float) else value for key, value in metrics.items()},
                        "actions": actions})
        for key in totals:
            totals[key] += row[key]

    total_roas = totals["gmv"] / totals["spend"] if totals["spend"] else None
    out = {
        "mode": "diagnose", "market": "Indonesia", "currency": "IDR",
        "cost_model": model, "target_acos": args.target_acos, "target_roas": target_roas,
        "sample_thresholds": {"min_impressions": args.min_impressions,
                              "min_clicks_zero_order": args.min_clicks_zero_order,
                              "ctr_warning_pct": args.ctr_warning,
                              "cvr_warning_pct": args.cvr_warning},
        "warnings": (["No sample-sufficiency threshold configured; interpret campaign sample sizes manually."]
                     if not args.min_impressions and not args.min_clicks_zero_order else []),
        "total": {"campaigns": len(results), "spend_idr": round(totals["spend"], 2),
                  "gmv_idr": round(totals["gmv"], 2), "orders": totals["orders"],
                  "clicks": totals["clicks"], "impressions": totals["impressions"],
                  "roas": round(total_roas, 2) if total_roas else None,
                  "net_contribution_idr": round(model["pre_ad_contribution_idr"] / model["price_idr"] * totals["gmv"] - totals["spend"], 2)},
        "campaigns": sorted(results, key=lambda item: (item["grade"], -(item["roas"] or 0))),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if not args.json:
        print(f"\nBreak-even ROAS {break_even_roas} | Target ROAS {target_roas} | Overall ROAS {out['total']['roas']} | Net contribution {fmt_idr(out['total']['net_contribution_idr'])}")
        for campaign in out["campaigns"]:
            print(f"[{campaign['grade']}] {campaign['campaign']} | ROAS {campaign['roas']} | Spend {fmt_idr(campaign['spend_idr'])} | Orders {campaign['orders']}")
            for action in campaign["actions"]:
                print(f"  - {action}")
        for warning in model["fee_warnings"]:
            print(f"[WARN] {warning}")
        for warning in out["warnings"]:
            print(f"[WARN] {warning}")
    return 0


def add_cost_args(parser):
    parser.add_argument("--price", type=parse_idr, required=True, help="Selling price per unit (IDR)")
    parser.add_argument("--product-cost", type=parse_idr, required=True, help="Landed unit cost (IDR)")
    parser.add_argument("--shipping", type=parse_idr, default=0, help="Seller-paid last-mile shipping (IDR)")
    parser.add_argument("--first-leg", type=parse_idr, default=0, help="Inbound freight/customs cost per unit (IDR)")
    parser.add_argument("--platform", choices=PLATFORM_KEYS)
    parser.add_argument("--commission", type=float, default=None)
    parser.add_argument("--return", dest="return_rate", type=float, default=None)
    parser.add_argument("--tax", type=float, default=None)
    parser.add_argument("--extra-pct", type=float, default=None)
    parser.add_argument("--creator-commission", type=float, default=None)
    parser.add_argument("--fixed-fee", type=parse_idr, default=None)
    parser.add_argument("--units-per-order", type=float, default=1)


def main():
    parser = argparse.ArgumentParser(description="Indonesia advertising decision arithmetic (no execution)")
    sub = parser.add_subparsers(dest="command", required=True)
    calc = sub.add_parser("calc", help="Calculate break-even ROAS and affordable CPC")
    add_cost_args(calc)
    calc.add_argument("--target-acos", type=float)
    calc.add_argument("--cvr", type=float)
    calc.add_argument("--json", action="store_true")
    diagnose = sub.add_parser("diagnose", help="Analyze an ad report CSV and return P0/P1/P2 suggestions")
    add_cost_args(diagnose)
    diagnose.add_argument("--file", required=True)
    diagnose.add_argument("--target-acos", type=float, help="Your own target ACOS percent; omitted means no scale target is assumed")
    diagnose.add_argument("--min-impressions", type=int, default=0, help="Optional sample-sufficiency threshold; 0 disables it")
    diagnose.add_argument("--min-clicks-zero-order", type=int, default=0, help="Optional zero-order click threshold; 0 disables it")
    diagnose.add_argument("--ctr-warning", type=float, help="Optional CTR warning threshold in percent")
    diagnose.add_argument("--cvr-warning", type=float, help="Optional CVR warning threshold in percent")
    diagnose.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if getattr(args, "target_acos", None) is not None and args.target_acos <= 0:
        sys.exit("[INPUT_INVALID] --target-acos must be greater than 0")
    if getattr(args, "min_impressions", 0) < 0 or getattr(args, "min_clicks_zero_order", 0) < 0:
        sys.exit("[INPUT_INVALID] sample thresholds cannot be negative")
    for field in ("ctr_warning", "cvr_warning"):
        value = getattr(args, field, None)
        if value is not None and value < 0:
            sys.exit(f"[INPUT_INVALID] --{field.replace('_', '-')} cannot be negative")
    sys.exit(cmd_calc(args) if args.command == "calc" else cmd_diagnose(args))


if __name__ == "__main__":
    main()
