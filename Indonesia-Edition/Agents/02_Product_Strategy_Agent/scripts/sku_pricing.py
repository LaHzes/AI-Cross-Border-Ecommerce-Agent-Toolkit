#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""IDR SKU pricing calculator for Shopee Indonesia and TikTok Shop Indonesia.

This script performs arithmetic only. It does not infer missing platform fees.
Category/account-specific fees must be entered from the seller's current
Seller Center statement or fee page.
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

PLATFORMS_FILE = Path(__file__).with_name("platform_fees.json")
PLATFORM_KEYS = ("shopee_id", "tiktok_shop_id")


def load_platforms() -> dict:
    try:
        return json.loads(PLATFORMS_FILE.read_text(encoding="utf-8"))
    except OSError as exc:
        sys.exit(f"[ERROR] Cannot read {PLATFORMS_FILE.name}: {exc}")


def parse_idr(value: str) -> float:
    parsed = parse_localized_number(value, locale="id-ID", default=None)
    if parsed is None:
        raise argparse.ArgumentTypeError(f"Invalid IDR number: {value!r}")
    return float(parsed)


def fmt_idr(value: float | int | None) -> str:
    if value is None:
        return "—"
    return "Rp " + f"{float(value):,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")


class FeeModel:
    def __init__(self, preset: dict | None, args):
        self.preset = preset or {}
        self.currency_symbol = self.preset.get("currency_symbol", "Rp")
        self.units_per_order = float(getattr(args, "units_per_order", 1) or 1)
        if self.units_per_order <= 0:
            raise SystemExit("[INPUT_INVALID] --units-per-order must be greater than 0")

        self.commission_pct = self._required("commission_pct", getattr(args, "commission", None))
        self.tax_pct = self._required("tax_pct", getattr(args, "tax", None))
        self.fixed_fee_order = self._required("fixed_fee", getattr(args, "fixed_fee", None),
                                              required=self.preset.get("fixed_fee") is None and bool(self.preset))
        self.return_pct = self._optional("return_pct", getattr(args, "return_rate", None), 0.0)
        self.ad_pct = self._optional("ad_pct", getattr(args, "ad", None), 0.0)
        self.extra_pct = self._optional("extra_pct", getattr(args, "extra_pct", None), 0.0)
        self.creator_commission_pct = self._optional(
            "creator_commission_pct", getattr(args, "creator_commission", None), 0.0)
        self.target_margin_pct = self._optional("target_margin_pct", getattr(args, "target_margin", None), 32.0)
        self.fixed_fee_per_unit = self.fixed_fee_order / self.units_per_order
        percent_values = {
            "commission_pct": self.commission_pct,
            "tax_pct": self.tax_pct,
            "return_pct": self.return_pct,
            "ad_pct": self.ad_pct,
            "extra_pct": self.extra_pct,
            "creator_commission_pct": self.creator_commission_pct,
        }
        for name, value in percent_values.items():
            if not 0 <= value <= 100:
                raise SystemExit(f"[INPUT_INVALID] {name} must be between 0 and 100")
        if not 0 <= self.target_margin_pct < 100:
            raise SystemExit("[INPUT_INVALID] target_margin_pct must be between 0 and 100")
        if self.fixed_fee_order < 0:
            raise SystemExit("[INPUT_INVALID] fixed_fee cannot be negative")

    def _required(self, key: str, cli_value, required: bool = True) -> float:
        if cli_value is not None:
            return float(cli_value)
        value = self.preset.get(key)
        if value is not None:
            return float(value)
        if required:
            raise SystemExit(f"[INPUT_MISSING] {key} is not configured for this platform. Supply the matching CLI option from Seller Center.")
        return 0.0

    def _optional(self, key: str, cli_value, default: float) -> float:
        if cli_value is not None:
            return float(cli_value)
        value = self.preset.get(key)
        return float(value) if value is not None else default

    def margin(self, price: float, cost: float) -> dict:
        percent_costs = (self.commission_pct + self.return_pct + self.tax_pct +
                         self.extra_pct + self.creator_commission_pct)
        pre_ad = price - cost - price * percent_costs / 100 - self.fixed_fee_per_unit
        net = pre_ad - price * self.ad_pct / 100
        return {
            "pre_ad_margin": round(pre_ad, 2),
            "pre_ad_rate": round(pre_ad / price, 4) if price else 0,
            "net_margin": round(net, 2),
            "net_rate": round(net / price, 4) if price else 0,
            "commission_pct_applied": self.commission_pct,
            "creator_commission_pct_applied": self.creator_commission_pct,
            "fixed_fee_order_applied": round(self.fixed_fee_order, 2),
            "fixed_fee_per_unit_applied": round(self.fixed_fee_per_unit, 2),
            "tax_pct_applied": self.tax_pct,
            "extra_pct_applied": self.extra_pct,
        }

    def _solve(self, cost: float, ad_pct: float, target_margin_pct: float) -> float | None:
        pct = (self.commission_pct + self.return_pct + self.tax_pct + self.extra_pct +
               self.creator_commission_pct + ad_pct + target_margin_pct) / 100
        if pct >= 1:
            return None
        return round((cost + self.fixed_fee_per_unit) / (1 - pct), 2)

    def break_even_price(self, cost: float) -> float | None:
        return self._solve(cost, 0.0, 0.0)

    def target_price(self, cost: float) -> float | None:
        return self._solve(cost, self.ad_pct, self.target_margin_pct)

    def warnings(self) -> list[str]:
        out = []
        if self.fixed_fee_order > 0 and self.units_per_order == 1:
            out.append("Fixed order fee is allocated to one unit; if this SKU is usually ordered in multiples, set --units-per-order.")
        if self.return_pct == 0:
            out.append("Return/refund loss reserve is 0%; add --return if you want to include it.")
        if self.ad_pct == 0:
            out.append("Advertising cost is 0%; add --ad to model advertising spend.")
        if self.extra_pct == 0:
            out.append("No extra platform/program fee is included; add --extra-pct when applicable.")
        if self.creator_commission_pct == 0 and self.preset.get("label", "").startswith("TikTok"):
            out.append("Creator/Affiliate commission is 0%; add --creator-commission when applicable.")
        return out


def resolve_preset(args, platforms: dict) -> dict | None:
    key = getattr(args, "platform", None)
    if not key:
        return None
    if key not in PLATFORM_KEYS or key not in platforms:
        sys.exit(f"[INPUT_MISSING] Unknown platform {key!r}. Supported platforms: {', '.join(PLATFORM_KEYS)}")
    return platforms[key]


def add_fee_args(parser):
    parser.add_argument("--platform", choices=PLATFORM_KEYS, help="Platform preset: shopee_id or tiktok_shop_id")
    parser.add_argument("--commission", type=float, help="Platform commission %% from Seller Center (required)")
    parser.add_argument("--return", dest="return_rate", type=float, default=None, help="Seller return/refund reserve %%")
    parser.add_argument("--ad", type=float, default=None, help="Advertising cost %% of selling price")
    parser.add_argument("--tax", type=float, default=None, help="Applicable tax reserve %% (required)")
    parser.add_argument("--extra-pct", type=float, default=None, help="Other platform/program fee %%")
    parser.add_argument("--creator-commission", type=float, default=None, help="TikTok Creator/Affiliate commission %%")
    parser.add_argument("--fixed-fee", type=parse_idr, default=None, help="Fixed fee per completed order (IDR)")
    parser.add_argument("--units-per-order", type=float, default=1, help="Units of this SKU per completed order; allocates order-level fixed fee")
    parser.add_argument("--target-margin", type=float, default=None, help="Target net margin %% (default 32)")


def cmd_calc(args, platforms):
    if args.price <= 0 or args.cost < 0:
        raise SystemExit("[INPUT_INVALID] price must be > 0 and cost must be >= 0")
    preset = resolve_preset(args, platforms)
    fm = FeeModel(preset, args)
    m = fm.margin(args.price, args.cost)
    be = fm.break_even_price(args.cost)
    target = fm.target_price(args.cost)
    headroom = max(0.0, (m["net_rate"] - fm.target_margin_pct / 100) * args.price)
    out = {
        "mode": "calc", "market": "Indonesia", "currency": "IDR",
        "platform": args.platform or "custom", "price_idr": args.price, "cost_idr": args.cost,
        **m, "return_pct_applied": fm.return_pct, "ad_pct_applied": fm.ad_pct,
        "target_margin_pct": fm.target_margin_pct,
        "break_even_price_idr": be, "target_price_idr": target,
        "coupon_headroom_idr": round(headroom, 2),
        "break_even_roas": round(args.price / m["pre_ad_margin"], 2) if m["pre_ad_margin"] > 0 else None,
        "warnings": fm.warnings(),
        "notes": (preset or {}).get("notes", []),
    }
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if not args.json:
        print(f"\nPlatform: {(preset or {}).get('label', args.platform or 'Custom')} | Commission {fm.commission_pct:g}% | Tax {fm.tax_pct:g}%")
        print(f"Price {fmt_idr(args.price)} | Cost {fmt_idr(args.cost)} | Fixed fee/order {fmt_idr(fm.fixed_fee_order)}")
        print(f"Net margin {m['net_rate']:.1%} | Break-even price {fmt_idr(be)} | Target price {fmt_idr(target)} | Coupon headroom {fmt_idr(headroom)}")
        for note in fm.warnings():
            print(f"[WARN] {note}")
        for note in (preset or {}).get("notes", [])[:3]:
            print(f"[INFO] {note}")
    return 0


def cmd_matrix(args, platforms):
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    except OSError as exc:
        sys.exit(f"[ERROR] Cannot read CSV: {exc}")
    if not rows:
        sys.exit("[ERROR] CSV contains no data rows")
    headers = list(rows[0].keys())

    def find_col(*candidates):
        lowered = [h.strip().lower() for h in headers]
        for candidate in candidates:
            if candidate.lower() in lowered:
                return headers[lowered.index(candidate.lower())]
        return None

    name_col = find_col("角色", "名称", "sku", "role", "name") or headers[0]
    price_col = find_col("售价", "价格", "price", "harga")
    cost_col = find_col("到岸成本", "成本", "cost", "biaya")
    if not price_col or not cost_col:
        sys.exit(f"[ERROR] Could not identify price/cost columns. Headers: {headers}")

    fm = FeeModel(resolve_preset(args, platforms), args)
    results = []
    for row in rows:
        name = (row.get(name_col) or "?").strip()
        price = parse_localized_number(row.get(price_col), locale="id-ID", default=None)
        cost = parse_localized_number(row.get(cost_col), locale="id-ID", default=None)
        if price is None or cost is None or price <= 0 or cost <= 0:
            results.append({"sku": name, "error": "invalid or missing price/cost"})
            continue
        m = fm.margin(float(price), float(cost))
        vs_target = m["net_rate"] - fm.target_margin_pct / 100
        results.append({
            "sku": name, "price_idr": float(price), "cost_idr": float(cost),
            "pre_ad_margin_idr": m["pre_ad_margin"], "net_rate": m["net_rate"],
            "commission_pct_applied": m["commission_pct_applied"],
            "creator_commission_pct_applied": m["creator_commission_pct_applied"],
            "fixed_fee_per_unit_idr": m["fixed_fee_per_unit_applied"],
            "vs_target": round(vs_target, 4),
            "verdict": "on_target" if vs_target >= 0 else "below_target",
            "coupon_headroom_idr": max(0, round(vs_target * float(price), 2)),
            "break_even_price_idr": fm.break_even_price(float(cost)),
        })

    sorted_skus = sorted((r for r in results if "price_idr" in r), key=lambda x: x["price_idr"])
    ladder = [{"from": a["sku"], "to": b["sku"], "gap_idr": round(b["price_idr"] - a["price_idr"], 2),
               "gap_pct": round((b["price_idr"] - a["price_idr"]) / a["price_idr"], 4)}
              for a, b in zip(sorted_skus, sorted_skus[1:])]
    out = {"mode": "matrix", "market": "Indonesia", "currency": "IDR",
           "platform": args.platform or "custom", "target_margin_pct": fm.target_margin_pct,
           "skus": results, "price_ladder": ladder, "warnings": fm.warnings()}
    print(json.dumps(out, ensure_ascii=False, indent=2))
    if not args.json:
        print(f"\nPlatform: {(fm.preset or {}).get('label', args.platform or 'Custom')} | Target margin {fm.target_margin_pct:g}%")
        for row in results:
            if "error" in row:
                print(f"{row['sku']}: {row['error']}")
            else:
                print(f"{row['sku']}: {fmt_idr(row['price_idr'])} | net {row['net_rate']:.1%} | coupon headroom {fmt_idr(row['coupon_headroom_idr'])}")
        for warning in fm.warnings():
            print(f"[WARN] {warning}")
    return 0


def cmd_list_platforms(platforms):
    print("Supported Indonesia platforms (rates are account/category specific):")
    for key in PLATFORM_KEYS:
        item = platforms[key]
        commission = item.get("commission_pct")
        fixed = item.get("fixed_fee")
        print(f"- {key}: {item['label']} | commission={commission if commission is not None else 'REQUIRED'} | fixed_fee/order={fmt_idr(fixed)}")
        if item.get("commission_pct_options"):
            print(f"    Published category commission options (%): {', '.join(map(str, item['commission_pct_options']))}; select the exact account/category value.")
        for note in item.get("notes", [])[:2]:
            print(f"    {note}")
    return 0


def main():
    platforms = load_platforms()
    parser = argparse.ArgumentParser(description="Indonesia IDR SKU pricing calculator (no fee guessing)")
    parser.add_argument("--list-platforms", action="store_true")
    sub = parser.add_subparsers(dest="command")

    calc = sub.add_parser("calc", help="Single SKU: margin, break-even price, target price and coupon headroom")
    add_fee_args(calc)
    calc.add_argument("--cost", type=parse_idr, required=True, help="Landed unit cost (IDR)")
    calc.add_argument("--price", type=parse_idr, required=True, help="Selling price (IDR)")
    calc.add_argument("--json", action="store_true")

    matrix = sub.add_parser("matrix", help="SKU CSV margin matrix")
    add_fee_args(matrix)
    matrix.add_argument("--file", required=True)
    matrix.add_argument("--json", action="store_true")

    args = parser.parse_args()
    if args.list_platforms:
        sys.exit(cmd_list_platforms(platforms))
    if not args.command:
        parser.print_help()
        sys.exit(2)
    sys.exit(cmd_calc(args, platforms) if args.command == "calc" else cmd_matrix(args, platforms))


if __name__ == "__main__":
    main()
