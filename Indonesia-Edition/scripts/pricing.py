"""Simple IDR unit-economics calculator with explicit platform fee inputs."""
from __future__ import annotations

import argparse
import json


def calculate(price, cost, commission, tax, fixed_fee, ad=0.0, returns=0.0,
              creator=0.0, extra=0.0, target_margin=0.0, units_per_order=1):
    if price <= 0 or cost < 0 or fixed_fee < 0 or units_per_order < 1:
        raise ValueError("price must be positive; costs/fees non-negative; units_per_order >= 1")
    rates = [commission, tax, ad, returns, creator, extra, target_margin]
    if any(x < 0 or x >= 100 for x in rates):
        raise ValueError("percentage inputs must be between 0 and 100")
    variable_pct = sum([commission, tax, ad, returns, creator, extra]) / 100
    if variable_pct >= 1:
        raise ValueError("combined variable fee rate must be below 100%")
    fixed_per_unit = fixed_fee / units_per_order
    variable_cost = price * variable_pct
    contribution = price - cost - fixed_per_unit - variable_cost
    break_even = (cost + fixed_per_unit) / (1 - variable_pct)
    target_rate = variable_pct + target_margin / 100
    target_price = None if target_rate >= 1 else (cost + fixed_per_unit) / (1 - target_rate)
    return {
        "currency": "IDR",
        "platform": None,
        "price_idr": round(price, 2),
        "cost_idr": round(cost, 2),
        "fixed_fee_per_unit_idr": round(fixed_per_unit, 2),
        "variable_fee_pct": round(variable_pct * 100, 4),
        "contribution_idr": round(contribution, 2),
        "margin_pct": round(contribution / price * 100, 4),
        "break_even_price_idr": round(break_even, 2),
        "target_price_idr": None if target_price is None else round(target_price, 2),
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--platform", choices=["shopee_id", "tiktok_shop_id"], required=True)
    p.add_argument("--price", type=float, required=True)
    p.add_argument("--cost", type=float, required=True)
    p.add_argument("--commission", type=float, required=True)
    p.add_argument("--tax", type=float, required=True)
    p.add_argument("--fixed-fee", type=float, required=True)
    p.add_argument("--ad", type=float, default=0)
    p.add_argument("--return-rate", type=float, default=0)
    p.add_argument("--creator", type=float, default=0)
    p.add_argument("--extra", type=float, default=0)
    p.add_argument("--target-margin", type=float, default=0)
    p.add_argument("--units-per-order", type=int, default=1)
    args = p.parse_args()
    result = calculate(args.price, args.cost, args.commission, args.tax, args.fixed_fee,
                       args.ad, args.return_rate, args.creator, args.extra,
                       args.target_margin, args.units_per_order)
    result["platform"] = args.platform
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
