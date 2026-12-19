#!/usr/bin/env python3
"""Load the Etsy Pulse 50-shop sample and print the top shops by sales added in the last 28 days.

Full snapshot (30,346 shops, $19 one-time CSV): https://buy.stripe.com/cNi4gz3lacSIblhcR1bsc01?client_reference_id=gh
More: https://www.etsypulse.ca
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SAMPLE = os.path.join(HERE, "sample_50_fast_growing_etsy_shops.csv")


def load(path=SAMPLE):
    with open(path, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def main():
    rows = load()
    rows.sort(key=lambda r: -int(r["sales_last_28d"] or 0))
    total = sum(int(r["sales_last_28d"] or 0) for r in rows)
    print(f"{len(rows)} shops in sample; {total:,} sales added in the last 28 days")
    print(f"{'shop':<24}{'sales_last_28d':>15}{'sales_last_7d':>15}  country")
    for r in rows[:10]:
        print(f"{r['shop']:<24}{int(r['sales_last_28d']):>15,}{int(r['sales_last_7d'] or 0):>15,}  {r['country'] or '(unknown)'}")
    print("\nFull snapshot: https://buy.stripe.com/cNi4gz3lacSIblhcR1bsc01?client_reference_id=gh  |  https://www.etsypulse.ca")


if __name__ == "__main__":
    main()
