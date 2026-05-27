import json
from collections import Counter

# Load files
with open("dataset/events.json", "r") as f:
    events = json.load(f)

with open("dataset/speaker-meta.json", "r") as f:
    speakers = json.load(f)

print("Total Events:", len(events))
print("Total Speakers:", len(speakers))

# Topic analysis
topics = Counter()

for event in events:
    if "topics" in event:
        topics.update(event["topics"])

print("\nTop Topics:")
for topic, count in topics.most_common(5):
    print(f"{topic}: {count}")