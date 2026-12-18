# Etsy Fast-Growing Shops: 50-Shop Sample (Dec 17, 2026 snapshot)

By **Etsy Pulse** (Publicrecords Data). Not affiliated with Etsy, Inc.

This is a free 50-shop sample of the **Etsy Pulse fast-growing Etsy shops snapshot**: real shops whose sales grew, measured from our own daily reads of public Etsy shop sales counts. It is a snapshot, not a live feed.

## 10 rows from the free sample

The first 10 shops of the free 50-shop sample, sorted by sales added in the last 28 days (Dec 17, 2026 snapshot). The full sample is in [`sample_50_fast_growing_etsy_shops.csv`](sample_50_fast_growing_etsy_shops.csv), and you can browse 50 niche pages in the [niche explorer](https://geminigeorge22.github.io/etsy-fast-growing-shops-dataset/).

| # | Shop | Headline | Sales added (28 days) | Sales added (7 days) | 28-day growth | Lifetime sales | Country |
|---|---|---|---|---|---|---|---|
| 1 | [Lamoriea](https://www.etsy.com/shop/Lamoriea) | Bridesmaid Gifts, Wedding Favors & Decorations,Tumblers | 39,074 | 4,387 | 6.8% | 611,401 | United Kingdom |
| 2 | [WisconsinKrafts](https://www.etsy.com/shop/WisconsinKrafts) | Turning Your Memories into Meaningful Gifts! | 33,061 | 1,842 | 112.0% | 62,574 | United States |
| 3 | [MiraGiftsWorld](https://www.etsy.com/shop/MiraGiftsWorld) | Personalized Gifts for Any Occasion \| Shipped Next Day | 24,698 | 8,881 | 7.8% | 342,416 | United States |
| 4 | [fromwillow](https://www.etsy.com/shop/fromwillow) | Personalised Gifts For Your Loved Ones | 18,671 | 3,525 | 5.0% | 392,006 | United Kingdom |
| 5 | [SeedCult](https://www.etsy.com/shop/SeedCult) | Rare Seeds, Plants, Botanicals and Handmade Smudges. | 18,032 | 3,628 | 1.7% | 1,073,137 | United States |
| 6 | [UpTopNorth](https://www.etsy.com/shop/UpTopNorth) | Custom Pet Gifts | 16,954 | 2,987 | 10.8% | 173,964 | United States |
| 7 | [MJsOffTheHookDesigns](https://www.etsy.com/shop/MJsOffTheHookDesigns) | Unique Crochet Patterns for the Modern Crocheter | 16,472 | 2,317 | 2.8% | 598,200 | Canada |
| 8 | [TimoPersonalizedArt](https://www.etsy.com/shop/TimoPersonalizedArt) | — | 15,671 | 1,191 | 30.7% | 66,741 | Germany |
| 9 | [CuteLittleFabricShop](https://www.etsy.com/shop/CuteLittleFabricShop) | Small Shop Service, Large Shop Selection! | 15,302 | 3,394 | 2.1% | 737,785 | United States |
| 10 | [LuckFamilyCrafts](https://www.etsy.com/shop/LuckFamilyCrafts) | — | 15,113 | 1,829 | 11.3% | 149,043 | United States |

## Get the full list

- **Full snapshot, all 30,346 shops, one-time CSV for $19:** [Buy on Stripe](https://buy.stripe.com/cNi4gz3lacSIblhcR1bsc01?client_reference_id=gh)
- **Get the file, Etsy Pulse Weekly, $29/mo:** a fresh dated CSV of the full snapshot every Monday, plus all 50 niche CSVs. Cancel anytime via the [Stripe Customer Portal](https://billing.stripe.com/p/login/fZu9AT4pe7yogFB18jbsc00). No account or login needed. [Subscribe on Stripe](https://buy.stripe.com/00wcN5aNC8Cs1KH8ALbsc02?client_reference_id=gh)
- **Use it in your AI:** [Etsy Sales Tracker on Apify](https://apify.com/publicrecords/etsy-shop-velocity)
- **Etsy Pulse:** [https://www.etsypulse.ca](https://www.etsypulse.ca)
- **Live Etsy data on Apify:** [Etsy Search Scraper](https://apify.com/publicrecords/etsy-search-scraper) and [Etsy Trending Shops Finder](https://apify.com/publicrecords/etsy-trending-shops-finder)
- **Questions:** etsypulse@agentmail.to

## What's in the full snapshot (Dec 17, 2026 snapshot)

- **30,346 Etsy shops**, each with at least 100 sales added in the last 28 days and read within the last 7 days.
- Together these shops added **13.9 million+ sales in the last 28 days**.
- **3,618 shops grew their all-time total sales by 40% or more** in the last 28 days, and **1,203 shops doubled their all-time total sales in 28 days** (mostly newer shops with fewer earlier sales).
- **How growth is measured:** growth here is the shop's sales in the last 28 days divided by its all-time sales before those 28 days (28-day sales ÷ prior all-time sales). It is not month-over-month growth, so newer or smaller shops with fewer earlier sales score highest. A shop that "doubled" is a shop whose all-time total sales doubled in those 28 days.
- Top countries: United States 19,813 shops, United Kingdom 2,382, Canada 937, India 583, Ukraine 458.
- Snapshot date: Dec 17, 2026. Built from a panel of about 400,000 Etsy shops.

## What's in this sample

The 50 shops that added the most sales in the last 28 days. Together they added **597,532 sales in 28 days**; the top shop added **39,074**. The file is sorted by sales added in the last 28 days, highest first.

| Column | Meaning |
|---|---|
| `shop` | Etsy shop name |
| `shop_url` | Public Etsy shop URL |
| `headline` | Shop headline as shown on Etsy (Unknown if blank) |
| `total_sales` | Lifetime sales count at the last read |
| `sales_last_28d` | Sales added in the last 28 days (written only when the two readings are 26–30 days apart; at least 100) |
| `growth_28d_pct` | The shop's sales in the last 28 days divided by its all-time sales before those 28 days (28-day sales ÷ prior all-time sales), as a percent. Not month-over-month growth, so newer or smaller shops with fewer earlier sales score highest |
| `sales_last_7d` | Sales added in the last 7 days (written only when the two readings are 6–8 days apart; blank otherwise) |
| `sales_7d_days` | Real span in integer days between the two readings behind `sales_last_7d` (always filled) |
| `sales_28d_days` | Real span in integer days between the two readings behind `sales_last_28d` (always filled; 26–30 days for all included rows) |
| `active_listings` | Active listings (blank if unknown) |
| `reviews` | Review count |
| `rating` | Average rating |
| `last_read` | Date we last read the shop |
| `location` | Shop location as shown on Etsy (blank if unknown) |
| `country` | Country parsed from the location (blank if unknown) |

Unknown values are shown as "Unknown" in the sample file, never filled with 0.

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
- `niches/`: 50 static niche pages (top 10 shops each) from the Dec 17, 2026 snapshot
