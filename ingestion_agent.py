from google_play_scraper import reviews, Sort
from datetime import datetime
import json, os

def fetch_daily_reviews(app_id, date):
    target = datetime.strptime(date, "%Y-%m-%d").date()

    result, _ = reviews(
        app_id,
        lang="en",
        country="in",
        sort=Sort.NEWEST,
        count=300
    )

    daily = [
        {
            "text": r["content"],
            "date": r["at"].date().isoformat()
        }
        for r in result if r["at"].date() == target
    ]

    os.makedirs("data/raw", exist_ok=True)
    json.dump(daily, open(f"data/raw/{date}.json", "w"), indent=2)

    return daily
