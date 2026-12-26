"""Writes the latest view count from repo-pulse into README.md."""
import json
import re
import sys
import urllib.request
from pathlib import Path

URL = "https://raw.githubusercontent.com/finddme/repo-pulse/main/cards/summary.json"


def sentence(summary):
    text = f'{summary["two_weeks"]["v"]:,} views on my public repositories in the last 14 days'
    saved = summary["all_time"]
    return text + (f', {saved["v"]:,} since {saved["since"]}' if saved else "")


if __name__ == "__main__":
    with urllib.request.urlopen(URL, timeout=30) as r:
        text = sentence(json.load(r))
    readme = Path(__file__).resolve().parent.parent / "README.md"
    new, count = re.subn(r"(<!-- PULSE:START -->).*?(<!-- PULSE:END -->)",
                         lambda m: m[1] + text + m[2], readme.read_text(), flags=re.S)
    if count != 1:
        sys.exit("error: PULSE markers not found in README.md")
    readme.write_text(new)
    print(text)
