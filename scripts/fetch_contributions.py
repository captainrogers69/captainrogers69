"""Scrape the public contribution calendar and write data/contributions.json.

No token needed: reads https://github.com/users/<user>/contributions for the
last year, then once per calendar year since the account was created for the
lifetime stats. Repo count and join date come from the public REST API.

Standard library only: CI installs nothing, so no outside code runs with the
workflow's write token.
"""
import json
import os
import re
import urllib.request
from collections import defaultdict
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path

USERNAME = os.environ.get("GH_USER", "captainrogers69")
ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "contributions.json"

COUNT_RE = re.compile(r"^([\d,]+) contributions?")


HEADERS = {"User-Agent": "profile-art-bot"}


def get(url):
    """GET over HTTPS; raises on any HTTP error status, like raise_for_status()."""
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8")


class Calendar(HTMLParser):
    """Collects the day cells and their <tool-tip> texts from the calendar HTML."""

    def __init__(self):
        super().__init__()
        self.cells = []  # (id, date, level) of each td.ContributionCalendar-day[data-date]
        self.tips = {}  # tool-tip "for" id -> its text
        self._tip = None
        self._text = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "td" and "data-date" in a and "ContributionCalendar-day" in (a.get("class") or "").split():
            self.cells.append((a.get("id"), a["data-date"], a.get("data-level")))
        elif tag == "tool-tip":
            self._tip, self._text = a.get("for"), []

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self._tip is not None:
            self.tips[self._tip] = "".join(self._text).strip()
            self._tip = None

    def handle_data(self, data):
        if self._tip is not None:
            self._text.append(data)


def fetch_days(year=None):
    url = f"https://github.com/users/{USERNAME}/contributions"
    if year:
        url += f"?from={year}-01-01&to={year}-12-31"
    cal = Calendar()
    cal.feed(get(url))
    cal.close()

    tips = {}
    for tip_for, text in cal.tips.items():
        m = COUNT_RE.match(text)
        tips[tip_for] = int(m.group(1).replace(",", "")) if m else 0

    days = []
    for cell_id, day, level in cal.cells:
        if year and not day.startswith(str(year)):
            continue  # yearly calendars pad with days from neighbouring years
        days.append({
            "date": day,
            "count": tips.get(cell_id, 0),
            "level": int(level or 0),
        })
    if not days:
        raise SystemExit("no contribution cells found; GitHub markup changed?")
    days.sort(key=lambda d: d["date"])
    return days


def longest_streak(days):
    longest = run = 0
    for d in days:
        run = run + 1 if d["count"] else 0
        longest = max(longest, run)
    return longest


def streaks(days):
    longest = longest_streak(days)

    # Current streak may start yesterday: today not over yet.
    current = 0
    rev = list(reversed(days))
    if rev and rev[0]["count"] == 0:
        rev = rev[1:]
    for d in rev:
        if not d["count"]:
            break
        current += 1
    return current, longest


def lifetime():
    user = json.loads(get(f"https://api.github.com/users/{USERNAME}"))
    since = datetime.fromisoformat(user["created_at"].replace("Z", "+00:00")).year

    days, per_year = [], {}
    for year in range(since, date.today().year + 1):
        year_days = fetch_days(year)
        per_year[str(year)] = sum(d["count"] for d in year_days)
        days += year_days
    best_year = max(per_year.items(), key=lambda kv: kv[1])
    return {
        "total": sum(per_year.values()),
        "longest_streak": longest_streak(days),
        "best_year": {"year": best_year[0], "count": best_year[1]},
        "since": since,
        "public_repos": user["public_repos"],
        "per_year": per_year,
    }


def main():
    days = fetch_days()
    current, longest = streaks(days)

    monthly = defaultdict(int)
    for d in days:
        monthly[d["date"][:7]] += d["count"]
    best_day = max(days, key=lambda d: d["count"])
    busiest = max(monthly.items(), key=lambda kv: kv[1])

    data = {
        "user": USERNAME,
        "generated": date.today().isoformat(),
        "days": days,
        "stats": {
            "total": sum(d["count"] for d in days),
            "active_days": sum(1 for d in days if d["count"]),
            "current_streak": current,
            "longest_streak": longest,
            "best_day": {"date": best_day["date"], "count": best_day["count"]},
            "busiest_month": {"month": busiest[0], "count": busiest[1]},
            "monthly": dict(sorted(monthly.items())),
        },
        "lifetime": lifetime(),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, indent=2) + "\n")
    s = data["stats"]
    life = data["lifetime"]
    print(f"{len(days)} days, {s['total']} contributions, "
          f"streak {s['current_streak']} (longest {s['longest_streak']}); "
          f"lifetime {life['total']} since {life['since']}")


if __name__ == "__main__":
    main()
