import json

import requests

from config import API_URL, USER_AGENT, REQUEST_TIMEOUT_SECONDS, RC_LIMIT


def fetch_recent_changes(since=None):
    params = {
        "action": "query",
        "list": "recentchanges",
        "rcprop": "title|ids|timestamp|flags|user|sizes",
        "rcnamespace": 0,
        "rctype": "edit|new",
        "rclimit": RC_LIMIT,
        "format": "json",
        "formatversion": 2,
    }
    if since:
        params["rcend"] = since

    headers = {"User-Agent": USER_AGENT}
    changes = []

    while True:
        response = requests.get(
            API_URL, params=params, headers=headers, timeout=REQUEST_TIMEOUT_SECONDS
        )
        response.raise_for_status()
        data = response.json()
        if "error" in data:
            raise RuntimeError(f"API error: {data['error']}")

        changes.extend(data["query"]["recentchanges"])
        if since is None or "continue" not in data:
            break
        params.update(data["continue"])

    return {"query": {"recentchanges": changes}}

if __name__ == "__main__":
    data = fetch_recent_changes()
    changes = data["query"]["recentchanges"]

    print("API Connection Successful!")
    print("Total Changes:", len(changes))
    print(json.dumps(changes[:2], indent=4, ensure_ascii=False))