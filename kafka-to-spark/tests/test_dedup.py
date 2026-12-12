import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from config import FALLBACK_PATH, STATE_DB_PATH
from deduplicator import Deduplicator
from transformer import transform

TEST_DB = STATE_DB_PATH.parent / "test_dedup.db"
TEST_DB.unlink(missing_ok=True)

with open(FALLBACK_PATH, encoding="utf-8") as file:
    records, _ = transform(json.load(file))

for run in (1, 2):
    dedup = Deduplicator(TEST_DB)
    new_count = 0
    for record in records:
        if dedup.is_new(record["rcid"]):
            dedup.mark_seen(record["rcid"])
            new_count += 1
    dedup.close()
    print("Run", run, "new records:", new_count)