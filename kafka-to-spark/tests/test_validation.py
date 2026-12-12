import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from transformer import get_errors

good = {"rcid": 1, "title": "Cairo", "ns": 0, "timestamp": "2026-12-12T10:00:00Z",
        "bot": False, "oldlen": 10, "newlen": 20}

cases = [
    ("good record", good, []),
    ("wrong namespace", {**good, "ns": 1}, ["ns"]),
    ("missing rcid", {**good, "rcid": None}, ["rcid"]),
    ("bot is text", {**good, "bot": "false"}, ["bot"]),
    ("bad timestamp", {**good, "timestamp": "yesterday"}, ["timestamp"]),
    ("missing oldlen is allowed", {**good, "oldlen": None}, []),
]

for name, record, expected in cases:
    result = "PASS" if get_errors(record) == expected else "FAIL"
    print(result, "-", name)