import os, json, pandas as pd
from datetime import datetime, timedelta

def build_trend(target_date, window=30):
    target = datetime.strptime(target_date, "%Y-%m-%d").date()
    dates = [(target - timedelta(days=i)).isoformat() for i in range(window)][::-1]

    data, topics = {}, set()

    for d in dates:
        path = f"data/processed/{d}.json"
        if os.path.exists(path):
            counts = json.load(open(path))
            data[d] = counts
            topics |= counts.keys()
        else:
            data[d] = {}

    rows = []
    for t in sorted(topics):
        row = {"Topic": t}
        for d in dates:
            row[d] = data[d].get(t, 0)
        rows.append(row)

    return pd.DataFrame(rows)
