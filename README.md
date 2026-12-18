# Etsy Fast-Growing Shops: 50-Shop Sample

By **Etsy Pulse** (Publicrecords Data). Not affiliated with Etsy, Inc.

This is a free 50-shop sample of the **Etsy Pulse fast-growing Etsy shops snapshot**: real shops whose sales grew, measured from our own daily reads of public Etsy shop sales counts (live sales data).

## Get the full list

- **Full snapshot, all 58,208 shops, one-time CSV for $19:** [Buy on Stripe](https://buy.stripe.com/cNi4gz3lacSIblhcR1bsc01)
- **Etsy Pulse:** [https://www.etsypulse.ca](https://www.etsypulse.ca)
- **Live Etsy data on Apify:** [Etsy Search Scraper](https://apify.com/publicrecords/etsy-search-scraper) and [Etsy Trending Shops Finder](https://apify.com/publicrecords/etsy-trending-shops-finder)
- **Questions:** etsypulse@agentmail.to

## What's in the full snapshot (Dec 18, 2026 run)

- **58,208 Etsy shops**, each with at least 100 sales added in the last 28 days and read within the last 7 days.
- Together these shops added **31.5 million+ sales in the last 28 days**.
- **8,623 shops grew their lifetime sales by 40% or more** in the last 28 days, and **3,323 doubled or more**.
- Top countries: United States 38,674 shops, United Kingdom 4,606, Canada 1,697, India 986, Ukraine 791.
- Snapshot date: Dec 17, 2026. Built from a panel of about 400,000 Etsy shops.

## What's in this sample

The 50 shops that added the most sales in the last 28 days. Together they added **962,399 sales in 28 days**; the top shop added **59,310**. The file is sorted by sales added in the last 28 days, highest first.

| Column | Meaning |
|---|---|
| `shop` | Etsy shop name |
| `shop_url` | Public Etsy shop URL |
| `headline` | Shop headline as shown on Etsy (may be blank) |
| `total_sales` | Lifetime sales count at the last read |
| `sales_last_28d` | Sales added in the last 28 days |
| `growth_28d_pct` | Sales added in the last 28 days as a percent of lifetime sales before that window |
| `sales_last_7d` | Sales added in the last 7 days |
| `active_listings` | Active listings (blank if unknown) |
| `reviews` | Review count |
| `rating` | Average rating |
| `last_read` | Date we last read the shop |
| `location` | Shop location as shown on Etsy (blank if unknown) |
| `country` | Country parsed from the location (blank if unknown) |

Unknown values are left blank, never filled with 0.

## What this data cannot show

- It covers shops in our tracked panel, not every Etsy shop.
- Sales counts are Etsy's public lifetime counters; revenue, prices and traffic are not included.
- It is a snapshot as of Dec 17, 2026, not a live feed.

## Files in this repo

- `sample_50_fast_growing_etsy_shops.csv`: the 50-shop sample
- `load_sample.py`: a small Python starter script (standard library only) that loads the sample and prints the top shops

## Quick start

```bash
python3 load_sample.py
```
