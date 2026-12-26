"""Copies an Atom feed with plain-text titles: clean_feed.py URL OUTPUT

The blog puts <span> tags inside post titles, which feed readers drop together
with the words inside them.
"""
import html
import re
import sys
import urllib.request
from pathlib import Path


def plain(match):
    text = html.unescape(re.sub(r"<[^>]+>", "", match.group(1)))
    return f"<title>{html.escape(' '.join(text.split()))}</title>"


def clean(feed):
    feed = re.sub(r"<title>(.*?)</title>", plain, feed, flags=re.S)
    return feed.replace('href="http://finddme.github.io', 'href="https://finddme.github.io')


if __name__ == "__main__":
    url, output = sys.argv[1:]
    with urllib.request.urlopen(url, timeout=60) as r:
        Path(output).write_text(clean(r.read().decode()))
