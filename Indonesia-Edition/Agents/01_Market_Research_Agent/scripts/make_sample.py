#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate a synthetic Indonesian category export for parser smoke tests.

The generated rows are invented test fixtures, not real market observations.
"""
import argparse
import csv
import random
from pathlib import Path

random.seed(20261204)
BRANDS = ["MerekA"] * 6 + ["MerekB"] * 4 + ["MerekC"] * 3 + ["Generik"] * 12 + ["Tanpa Merek"] * 15 + ["Lainnya"] * 10
SELLERS = ["TokoBesar1"] * 8 + ["TokoBesar2"] * 6 + ["TokoBesar3"] * 5 + [f"TokoKecil{i:02d}" for i in range(1, 32)]
POWERS = ["350W", "500W", "500W", "500W", "800W"]
LOADS = ["100kg", "120kg", "150kg", "150kg", "150kg"]
PRICE_ANCHORS = [
    (1_500_000, 40), (1_700_000, 90), (1_850_000, 160), (2_000_000, 210),
    (2_150_000, 230), (2_300_000, 190), (2_450_000, 120), (2_600_000, 70),
    (2_800_000, 40), (3_050_000, 20),
]


def price_for(index):
    anchor, _ = PRICE_ANCHORS[index % len(PRICE_ANCHORS)]
    return round(anchor + random.uniform(-90_000, 90_000), 0)


def sales_for(price):
    base = min(PRICE_ANCHORS, key=lambda item: abs(item[0] - price))[1]
    return max(0, int(random.gauss(base, base * 0.45)))


def dirty(value):
    style = random.choice(["plain", "thousands_dot", "currency", "currency_decimal"])
    if isinstance(value, float):
        if style == "currency":
            return f"Rp {value:,.0f}".replace(",", ".")
        if style == "currency_decimal":
            return f"Rp {value:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
        return f"{value:.0f}"
    if style == "thousands_dot":
        return f"{value:,}".replace(",", ".")
    if style == "currency":
        return f"Rp {value:,}".replace(",", ".")
    return str(value)


def main():
    parser = argparse.ArgumentParser(description="Generate synthetic Indonesia test data (not real market data)")
    default_output = Path(__file__).resolve().parent.parent / "samples" / "sample_indonesia.csv"
    parser.add_argument("-o", "--output", default=str(default_output))
    parser.add_argument("-n", "--rows", type=int, default=50)
    args = parser.parse_args()
    if args.rows <= 0:
        parser.error("--rows must be greater than 0")
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    header = ["Nama Produk", "Harga", "Penjualan Bulanan", "Omzet Bulanan", "Penjual", "Merek", "Rating", "Jumlah Ulasan", "Umur Listing", "Tautan Produk"]
    opportunity_slots = {3, 13, 23, 33}
    with open(args.output, "w", encoding="utf-8-sig", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        for index in range(args.rows):
            price = price_for(index)
            sales = sales_for(price)
            brand = BRANDS[index % len(BRANDS)]
            seller = SELLERS[index % len(SELLERS)]
            power, load = random.choice(POWERS), random.choice(LOADS)
            capacity = "10Ah" if price < 1_900_000 else "12Ah"
            if index in opportunity_slots and 1_900_000 <= price < 2_400_000:
                load = "200kg"
            title = f"Skuter Listrik Dewasa {power} {load} Baterai {capacity} Dapat Dilipat untuk Mobilitas Harian"
            if brand not in ("Generik", "Tanpa Merek", "Lainnya"):
                title = f"{brand} {title}"
            rating = round(random.uniform(4.0, 5.0), 1)
            reviews = max(0, int(random.gauss(sales * 0.6, sales * 0.3))) if sales else 0
            age = random.randint(20, 900)
            writer.writerow([title, dirty(price), dirty(sales), dirty(round(price * sales, 0)) if random.random() > 0.25 else "", seller, brand, rating, dirty(reviews), f"{age} hari", f"https://example.invalid/product/{100000 + index}"])
    print(f"Generated synthetic Indonesia fixture: {args.output} ({args.rows} rows; not real market data)")


if __name__ == "__main__":
    main()
