"""Fast Clutch.co B2B agency directory search using Apify synchronous dataset endpoint."""
import os
import requests

APIFY_TOKEN = os.environ["APIFY_TOKEN"]
ACTOR = "nktquan~clutch-b2b-agency-lead-scraper"


def search_agencies(category_path: str = "agencies/digital-marketing", country: str = "us", min_rating: float = 4.7, max_items: int = 20):
    url = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"
    payload = {
        "mode": "search",
        "categoryPath": category_path,
        "country": country,
        "minRating": min_rating,
        "excludeSponsored": True,
        "maxItems": max_items,
    }
    resp = requests.post(url, params={"token": APIFY_TOKEN}, json=payload, timeout=120)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    agencies = search_agencies()
    print(f"Fetched {len(agencies)} agencies")
    for a in agencies[:5]:
        print(f"{a.get('name')} | {a.get('rating')}* ({a.get('review_count')}) | {a.get('hourly_rate')} | {a.get('location')}")
