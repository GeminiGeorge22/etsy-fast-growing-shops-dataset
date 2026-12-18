# Etsy Fast-Growing Shops: 50-Shop Sample (Dec 17, 2026 snapshot)

By **Etsy Pulse** (Publicrecords Data). Not affiliated with Etsy, Inc.

This is a free 50-shop sample of the **Etsy Pulse fast-growing Etsy shops snapshot**: real shops whose sales grew, measured from our own daily reads of public Etsy shop sales counts. It is a snapshot, not a live feed.

## 10 rows from the free sample

The first 10 shops of the free 50-shop sample, sorted by sales added in the last 28 days (Dec 17, 2026 snapshot). The full sample is in [`sample_50_fast_growing_etsy_shops.csv`](sample_50_fast_growing_etsy_shops.csv), and you can browse 50 niche pages in the [niche explorer](https://geminigeorge22.github.io/etsy-fast-growing-shops-dataset/).

| # | Shop | Headline | Sales added (28 days) | Sales added (7 days) | 28-day growth | Lifetime sales | Country |
|---|---|---|---|---|---|---|---|
| 1 | [SilverRainSilver](https://www.etsy.com/shop/SilverRainSilver) | Eclectic Sterling Silver Jewellery | 59,310 | 13,313 | 2.7% | 2,277,874 | United Kingdom |
| 2 | [PaperSceneCo](https://www.etsy.com/shop/PaperSceneCo) | ✨ Welcome to Paper Scene, home of quality personalised | 52,891 | 15,963 | 13.0% | 458,605 | United Kingdom |
| 3 | [CaitlynMinimalist](https://www.etsy.com/shop/CaitlynMinimalist) | Custom Jewelry & More, Crafted with Love ♡ | 44,421 | 9,723 | 1.1% | 3,923,282 | United States |
| 4 | [Lamoriea](https://www.etsy.com/shop/Lamoriea) | Bridesmaid Gifts, Wedding Favors & Decorations,Tumblers | 39,074 | 4,387 | 6.8% | 611,401 | United Kingdom |
| 5 | [WarungBeads](https://www.etsy.com/shop/WarungBeads) | We do Beads and more, we back up our products! | 35,394 | 6,998 | 2.1% | 1,752,204 | United States |
| 6 | [WisconsinKrafts](https://www.etsy.com/shop/WisconsinKrafts) | Turning Your Memories into Meaningful Gifts! | 33,061 | 1,842 | 112.0% | 62,574 | United States |
| 7 | [OuferJewelry](https://www.etsy.com/shop/OuferJewelry) | Your Stop Shop for all Your Piercing Jewelry Needs | 28,772 | 5,640 | 3.8% | 794,557 | United States |
| 8 | [AmyEngravedGifts](https://www.etsy.com/shop/AmyEngravedGifts) | Luxury Velvet Personalise Pet Collars,Free Shipping | 26,841 | 4,467 | 5.4% | 526,891 | United Kingdom |
| 9 | [ModPawsUS](https://www.etsy.com/shop/ModPawsUS) | Modern Custom Pet Products - Transform Your Pet! | 26,149 | 4,640 | 6.6% | 422,120 | United States |
| 10 | [MiraGiftsWorld](https://www.etsy.com/shop/MiraGiftsWorld) | Personalized Gifts for Any Occasion \| Shipped Next Day | 24,698 | 8,881 | 7.8% | 342,416 | United States |

## Get the full list

- **Full snapshot, all 58,208 shops, one-time CSV for $19:** [Buy on Stripe](https://buy.stripe.com/cNi4gz3lacSIblhcR1bsc01?client_reference_id=gh)
- **Get the file, Etsy Pulse Weekly, $29/mo:** a fresh dated CSV of the full snapshot every Monday, plus all 50 niche CSVs. Cancel anytime via the [Stripe Customer Portal](https://billing.stripe.com/p/login/fZu9AT4pe7yogFB18jbsc00). No account or login needed. [Subscribe on Stripe](https://buy.stripe.com/00wcN5aNC8Cs1KH8ALbsc02?client_reference_id=gh)
- **Use it in your AI:** [Etsy Sales Tracker on Apify](https://apify.com/publicrecords/etsy-shop-velocity)
- **Etsy Pulse:** [https://www.etsypulse.ca](https://www.etsypulse.ca)
- **Live Etsy data on Apify:** [Etsy Search Scraper](https://apify.com/publicrecords/etsy-search-scraper) and [Etsy Trending Shops Finder](https://apify.com/publicrecords/etsy-trending-shops-finder)
- **Questions:** etsypulse@agentmail.to

## What's in the full snapshot (Dec 17, 2026 snapshot)

- **58,208 Etsy shops**, each with at least 100 sales added in the last 28 days and read within the last 7 days.
- Together these shops added **31.5 million+ sales in the last 28 days**.
- **8,623 shops grew their all-time total sales by 40% or more** in the last 28 days, and **3,323 shops doubled their all-time total sales in 28 days** (mostly newer shops with fewer earlier sales).
- **How growth is measured:** growth here is the shop's sales in the last 28 days divided by its all-time sales before those 28 days (28-day sales ÷ prior all-time sales). It is not month-over-month growth, so newer or smaller shops with fewer earlier sales score highest. A shop that "doubled" is a shop whose all-time total sales doubled in those 28 days.
- Top countries: United States 38,674 shops, United Kingdom 4,606, Canada 1,697, India 986, Ukraine 791.
- Snapshot date: Dec 17, 2026. Built from a panel of about 400,000 Etsy shops.

## What's in this sample

The 50 shops that added the most sales in the last 28 days. Together they added **962,399 sales in 28 days**; the top shop added **59,310**. The file is sorted by sales added in the last 28 days, highest first.

| Column | Meaning |
|---|---|
| `shop` | Etsy shop name |
| `shop_url` | Public Etsy shop URL |
| `headline` | Shop headline as shown on Etsy (Unknown if blank) |
| `total_sales` | Lifetime sales count at the last read |
| `sales_last_28d` | Sales added in the last 28 days |
| `growth_28d_pct` | The shop's sales in the last 28 days divided by its all-time sales before those 28 days (28-day sales ÷ prior all-time sales), as a percent. Not month-over-month growth, so newer or smaller shops with fewer earlier sales score highest |
| `sales_last_7d` | Sales added in the last 7 days |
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
