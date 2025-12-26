import argparse, os, json
from collections import defaultdict
from agents.ingestion_agent import fetch_daily_reviews
from agents.understanding_agent import extract_topics
from agents.normalization_agent import TopicRegistry
from agents.trend_aggregator import build_trend

parser = argparse.ArgumentParser()
parser.add_argument("--app", required=True)
parser.add_argument("--date", required=True)
args = parser.parse_args()

registry = TopicRegistry()
counts = defaultdict(int)

reviews = fetch_daily_reviews(args.app, args.date)

for r in reviews:
    result = extract_topics(r["text"])
    for issue in result["issues"]:
        topic = registry.normalize(issue)
        counts[topic] += 1

os.makedirs("data/processed", exist_ok=True)
json.dump(counts, open(f"data/processed/{args.date}.json","w"), indent=2)

os.makedirs("output", exist_ok=True)
df = build_trend(args.date)
df.to_csv(
    f"output/trend_report_{args.date}.csv",
    index=False,
    encoding="utf-8-sig"
)

print("✅ Trend report generated")
