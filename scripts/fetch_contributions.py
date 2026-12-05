"""Fetch public GitHub contribution calendar for Chaitan9130-ux using stdlib only."""

from __future__ import annotations

import json
import re
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

USERNAME = "Chaitan9130-ux"
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
OUT_FILE = DATA_DIR / "contributions.json"
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; readme-card-bot/1.0)"}


def fetch_text(url: str) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_contributions(html: str) -> dict:
    tip_counts: dict[str, int] = {}
    for for_id, body in re.findall(
        r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>(.*?)</tool-tip>', html, flags=re.S
    ):
        clean = re.sub(r"<[^>]+>", "", body).strip()
        if clean.startswith("No contributions"):
            tip_counts[for_id] = 0
        else:
            m = re.match(r"(\d+)\s+contribution", clean)
            if m:
                tip_counts[for_id] = int(m.group(1))

    day_pattern = re.compile(r'<td\b([^>]*\bdata-date="[^"]+"[^>]*)>', flags=re.S)
    days: list[dict] = []
    for attrs in day_pattern.findall(html):
        date_m = re.search(r'data-date="([^"]+)"', attrs)
        level_m = re.search(r'data-level="(\d+)"', attrs)
        id_m = re.search(r'id="([^"]+)"', attrs)
        if not date_m or not level_m:
            continue
        date_str = date_m.group(1)
        level = int(level_m.group(1))
        cell_id = id_m.group(1) if id_m else ""
        count = tip_counts[cell_id] if cell_id in tip_counts else {0: 0, 1: 1, 2: 3, 3: 6, 4: 10}.get(level, level)
        days.append({"date": date_str, "level": level, "count": count})

    days.sort(key=lambda d: d["date"])
    total = sum(d["count"] for d in days)
    active_days = sum(1 for d in days if d["count"] > 0)

    longest = 0
    running = 0
    for d in days:
        if d["count"] > 0:
            running += 1
            longest = max(longest, running)
        else:
            running = 0

    current = 0
    if days:
        idx = len(days) - 1
        if days[idx]["count"] == 0 and idx > 0 and days[idx - 1]["count"] > 0:
            idx -= 1
        while idx >= 0 and days[idx]["count"] > 0:
            current += 1
            idx -= 1

    best = max(days, key=lambda d: d["count"], default={"date": "", "count": 0})
    monthly_map: dict[str, int] = defaultdict(int)
    for d in days:
        monthly_map[d["date"][:7]] += d["count"]

    monthly = [{"month": ym, "total": monthly_map[ym]} for ym in sorted(monthly_map.keys())[-12:]]

    return {
        "username": USERNAME,
        "updated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "total_contributions": total,
        "active_days": active_days,
        "current_streak": {"length": current},
        "longest_streak": {"length": longest},
        "best_day": {"date": best["date"], "count": best["count"]},
        "monthly": monthly,
        "days": days,
    }


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    html = fetch_text(f"https://github.com/users/{USERNAME}/contributions")
    payload = parse_contributions(html)
    OUT_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Saved {len(payload['days'])} days, total={payload['total_contributions']}, active={payload['active_days']}")


if __name__ == "__main__":
    main()
