import json
from datetime import datetime

from config import FALLBACK_PATH


def to_record(change):
    return {
        "rcid": change.get("rcid"),
        "title": change.get("title"),
        "ns": change.get("ns"),
        "timestamp": change.get("timestamp"),
        "bot": change.get("bot"),
        "oldlen": change.get("oldlen"),
        "newlen": change.get("newlen"),
    }


def get_errors(record):
    errors = []

    if type(record["rcid"]) is not int:
        errors.append("rcid")
    if not isinstance(record["title"], str) or not record["title"]:
        errors.append("title")
    if record["ns"] != 0:
        errors.append("ns")
    try:
        datetime.strptime(record["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
    except (TypeError, ValueError):
        errors.append("timestamp")
    if type(record["bot"]) is not bool:
        errors.append("bot")
    for field in ("oldlen", "newlen"):
        if record[field] is not None and type(record[field]) is not int:
            errors.append(field)

    return errors


def transform(data):
    records = []
    rejected = 0

    for change in data["query"]["recentchanges"]:
        record = to_record(change)
        if get_errors(record):
            rejected += 1
        else:
            records.append(record)

    return records, rejected


if __name__ == "__main__":
    with open(FALLBACK_PATH, encoding="utf-8") as file:
        data = json.load(file)

    records, rejected = transform(data)

    print("Accepted:", len(records))
    print("Rejected:", rejected)