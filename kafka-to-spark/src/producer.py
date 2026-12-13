import json
import sys
import time
from datetime import datetime, timedelta

import requests
from kafka import KafkaProducer
from api_client import fetch_recent_changes
from config import POLL_INTERVAL_SECONDS, OVERLAP_SECONDS, FALLBACK_PATH
from deduplicator import Deduplicator
from transformer import transform

TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda value: json.dumps(value).encode("utf-8"),
) 
def publish(record):
        producer.send("wiki-edits", value=record).get(timeout=10)


def next_since(records):
    newest = max(record["timestamp"] for record in records)
    moment = datetime.strptime(newest, TIME_FORMAT) - timedelta(seconds=OVERLAP_SECONDS)
    return moment.strftime(TIME_FORMAT)


def process(data, dedup, source):
    records, rejected = transform(data)
    new_count = 0

    for record in reversed(records):  # oldest first
        if dedup.is_new(record["rcid"]):
            publish(record)
            dedup.mark_seen(record["rcid"])
            new_count += 1

    print(time.strftime("%H:%M:%S"), "|", source,
          "| Fetched:", len(records) + rejected, "| New:", new_count,
          "| Duplicates:", len(records) - new_count, "| Rejected:", rejected)

    return records


def run_fallback(dedup):
    with open(FALLBACK_PATH, encoding="utf-8") as file:
        process(json.load(file), dedup, "FALLBACK")


def poll_once(dedup, since):
    records = process(fetch_recent_changes(since), dedup, "LIVE")
    return next_since(records) if records else since


def main():
    dedup = Deduplicator()
    since = None
    try:
        if "--fallback" in sys.argv:
            run_fallback(dedup)
            return

        while True:
            try:
                since = poll_once(dedup, since)
            except (requests.RequestException, RuntimeError) as error:
                print("API error:", error)
                run_fallback(dedup)
            time.sleep(POLL_INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print("Stopped.")
    finally:
        dedup.close()


if __name__ == "__main__":
    main()