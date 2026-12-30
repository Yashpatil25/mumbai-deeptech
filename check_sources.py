"""Fetches every source and checks that the phrases each row relies on are still there."""
import html, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
from data import ROWS

def text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/140 Safari/537.36"})
    page = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page))).replace("’", "'").lower()

def check(job):
    name, url, phrases = job
    try:
        t = text(url)
        return name, url, [p for p in phrases if p.lower() not in t]
    except Exception as e:
        return name, url, [repr(e)]

jobs = [(r[1], u, p) for r in ROWS for _, u, p in r[9]]
bad = [x for x in ThreadPoolExecutor(6).map(check, jobs) if x[2]]
for name, url, missing in bad:
    print(name, url, missing, sep="\n  ")
print(len(jobs) - len(bad), "of", len(jobs), "sources agree")
sys.exit(bool(bad))
