from pathlib import Path

API_URL = "https://en.wikipedia.org/w/api.php"
USER_AGENT = "WikipediaEditPulse/1.0 (alaaoraby483@gmail.com; student project)"
REQUEST_TIMEOUT_SECONDS = 20
RC_LIMIT = 100

FALLBACK_PATH = Path(__file__).resolve().parent.parent / "data" / "fallback.json"
STATE_DB_PATH = Path(__file__).resolve().parent.parent / "state" / "seen.db"
POLL_INTERVAL_SECONDS = 30
OVERLAP_SECONDS = 60