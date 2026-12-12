# Kafka to Spark Pipeline

Wikipedia Edit Pulse: a Python producer that collects recent edits from the
MediaWiki Recent Changes API.

## Setup

Python 3.12. Run all commands from the repository root.

```
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r kafka-to-spark/requirements.txt
```

## Run

```
python kafka-to-spark/src/producer.py              # live mode, stop with Ctrl+C
python kafka-to-spark/src/producer.py --fallback   # read data/fallback.json once
```

## How it works

- Polls the API every 30 seconds with a 60-second overlap.
- Keeps only namespace 0 and rejects invalid records.
- Skips duplicate `rcid` values, stored in `state/seen.db` (SQLite).
- Uses `data/fallback.json` when the API request fails.

To replay the fallback data, delete `state/seen.db` first.

## Record schema

| Field | Type | Nullable |
|---|---|---|
| rcid | integer (64-bit) | No |
| title | string | No |
| ns | integer | No |
| timestamp | string (ISO 8601, UTC) | No |
| bot | boolean | No |
| oldlen | integer | Yes |
| newlen | integer | Yes |

## Tests

```
python kafka-to-spark/tests/test_validation.py
python kafka-to-spark/tests/test_dedup.py
```

## Status

Publishing to the Kafka topic `wiki-edits` is not connected yet.