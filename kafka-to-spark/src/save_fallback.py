import json

from api_client import fetch_recent_changes
from config import FALLBACK_PATH

data = fetch_recent_changes()

with open(FALLBACK_PATH, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=2, ensure_ascii=False)

print("Saved:", len(data["query"]["recentchanges"]), "changes")
print("File:", FALLBACK_PATH)