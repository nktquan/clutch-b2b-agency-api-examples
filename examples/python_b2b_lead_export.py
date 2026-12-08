"""Enriched Clutch.co B2B agency lead exporter (website, phone, LinkedIn, address, reviews -> CSV)."""
import csv
import os
import requests

APIFY_TOKEN = os.environ["APIFY_TOKEN"]
ACTOR = "nktquan~clutch-b2b-agency-lead-scraper"


def export_b2b_leads(category_path: str = "developers/artificial-intelligence", country: str = "us", max_items: int = 15):
    url = f"https://api.apify.com/v2/acts/{ACTOR}/run-sync-get-dataset-items"
    payload = {
        "mode": "search_and_detail",
        "categoryPath": category_path,
        "country": country,
        "minProjectSize": "25000",
        "minRating": 4.7,
        "excludeSponsored": True,
        "maxItems": max_items,
    }
    resp = requests.post(url, params={"token": APIFY_TOKEN}, json=payload, timeout=180)
    resp.raise_for_status()
    rows = resp.json()

    leads = []
    for r in rows:
        socials = r.get("social_links") or {}
        addr = r.get("address") or {}
        leads.append({
            "name": r.get("name"),
            "website": r.get("website"),
            "phone": r.get("phone"),
            "linkedin": socials.get("linkedin"),
            "rating": r.get("rating"),
            "review_count": r.get("review_count"),
            "hourly_rate": r.get("hourly_rate"),
            "min_project_size": r.get("min_project_size"),
            "employees": r.get("employees"),
            "founded_year": r.get("founded_year"),
            "city": addr.get("city") or r.get("location"),
            "region": addr.get("region"),
            "profile_url": r.get("profile_url"),
        })
    return leads


if __name__ == "__main__":
    leads = export_b2b_leads()
    with open("clutch_b2b_leads.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(leads[0].keys()) if leads else ["name", "website"])
        writer.writeheader()
        writer.writerows(leads)
    print(f"Saved {len(leads)} enriched B2B agency leads to clutch_b2b_leads.csv")
