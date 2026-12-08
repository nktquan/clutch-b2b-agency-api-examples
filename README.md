# Clutch.co B2B Agency Lead Scraper — API Examples (Python, cURL, n8n)

> **Part of [AutoNest US Data Hub](https://autonest.buzz/)** — headless-free US & B2B scraping APIs with Pay-Per-Event pricing.

Official code examples and n8n automation templates for the **[Clutch.co B2B Agency Lead Scraper](https://apify.com/nktquan/clutch-b2b-agency-lead-scraper)** on Apify Store.

Extract verified B2B software development, AI, digital marketing, SEO, design, and IT consulting agencies from Clutch.co without headless browser overhead.

## Key Features
- **Fast Directory Search (`mode: "search"`):** Pull ratings, review counts, minimum project size, hourly rate, employee count, location, and top service lines — **$1.40 / 1,000 agencies**.
- **Full Profile Lead Enrichment (`mode: "detail"` / `"search_and_detail"`):** Extracts clean official website URLs (`sameAs`), phone numbers, street addresses, founding years, LinkedIn/X/Facebook/GitHub profiles, and verified client reviews — **$3.50 / 1,000 agencies**.
- **Zero Headless Browser:** Sub-4-second execution with transparent 1:1 Pay-Per-Event billing.

## Quickstart (cURL)

```bash
curl -X POST "https://api.apify.com/v2/acts/nktquan~clutch-b2b-agency-lead-scraper/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "mode": "search_and_detail",
    "categoryPath": "developers",
    "country": "us",
    "minProjectSize": "25000",
    "hourlyRate": "50_99",
    "minRating": 4.7,
    "excludeSponsored": true,
    "maxItems": 15
  }'
```

## Quickstart (Python)

See [`examples/python_directory_search.py`](examples/python_directory_search.py) and [`examples/python_b2b_lead_export.py`](examples/python_b2b_lead_export.py).

```bash
pip install requests
export APIFY_TOKEN="your_apify_token"
python examples/python_b2b_lead_export.py
```

## Input Parameters

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `mode` | string | `"search"` | `"search"` ($1.40/1k), `"detail"` ($3.50/1k), or `"search_and_detail"` |
| `categoryPath` | string | `"developers"` | Clutch category path (`developers`, `web-developers`, `app-developers`, `developers/artificial-intelligence`, `agencies/digital-marketing`, `agencies/seo`, `agencies/design`, `it-services`) |
| `country` | string | `"us"` | Optional country prefix (`us`, `uk`, `ca`, `au`, `de`, `in`, `pl`) |
| `city` | string | `""` | Optional city slug (`new-york`, `austin`, `san-francisco`, `chicago`, `dallas`, `miami`) |
| `minProjectSize` | string | `""` | `1000`, `5000`, `10000`, `25000`, `50000`, `100000`, `250000` |
| `hourlyRate` | string | `""` | `under_25`, `25_49`, `50_99`, `100_149`, `150_199`, `200_300`, `300_plus` |
| `minRating` | number | `null` | Minimum Clutch rating (0–5) |
| `excludeSponsored` | boolean | `false` | Return only organic listings |
| `maxItems` | integer | `25` | 1–300 agencies per run |
| `urls` | string[] | `[]` | Specific `https://clutch.co/profile/...` URLs for `detail` mode |

## n8n Automation Template

Import [`n8n/clutch-b2b-lead-pipeline.json`](n8n/clutch-b2b-lead-pipeline.json) into n8n to automate weekly B2B agency prospecting into HubSpot, Clay, Airtable, or Google Sheets.

## More AutoNest Data APIs
- [AutoNest US Data Hub Catalog](https://autonest.buzz/)
- [Copart & IAAI Auto Auction Scraper](https://apify.com/nktquan/copart-iaai-live-auction-scraper)
- [Crexi Commercial Real Estate Scraper](https://apify.com/nktquan/crexi-commercial-real-estate-scraper)
- [CarGurus Used Car Deal Scraper](https://apify.com/nktquan/cargurus-used-car-scraper)
- [OfferUp Local Marketplace Scraper](https://apify.com/nktquan/offerup-marketplace-scraper)
- [Redfin US Real Estate & Sold Comps Scraper](https://apify.com/nktquan/redfin-real-estate-scraper)
- [Craigslist US Multi-Category & Deals Scraper](https://apify.com/nktquan/craigslist-multi-category-scraper)

## License
MIT
