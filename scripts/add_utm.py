#!/usr/bin/env python3
"""Keeps every link from a skill to our sites carrying utm_source=skills&utm_medium=<plugin>&utm_campaign=<skill>,
and gives every skill one free-key line next to its "Out of credits" rule. Safe to run again.
Run after adding a skill; scripts/validate.py fails on any untagged brand link."""
import re, sys, pathlib
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

ROOT = pathlib.Path(__file__).resolve().parents[1]
SIGNUP = {
    "hockey-data": "puckapi.com", "american-football-data": "endzoneapi.com", "basketball-data": "dunkapi.com", "baseball-data": "fastballapi.com",
    "soccer-data": "strikerapi.com", "tennis-data": "acesapi.com", "golf-data": "birdieapi.com", "mma-data": "fighterapi.com",
    "cricket-data": "yorkerapi.com", "sports-analytics-core": "app.sportsdatahq.com",
}
HOST_PLUGIN = {h: p for p, h in SIGNUP.items()}
BRAND_HOSTS = set(SIGNUP.values()) | {"sportsdatahq.com", "www.sportsdatahq.com"}
URL = re.compile(r"https?://[^\s)>\]`\"']+")
KEY_LINE = "- No key, or the server is not connected: say so once and give the free key (no card): {url}"
ANCHOR = re.compile(r"^- Out of credits:.*$", re.M)


def is_brand(url):
    host = urlsplit(url).hostname or ""
    return host in BRAND_HOSTS or (host.endswith(".sportsdatahq.com") and host != "mcp.sportsdatahq.com") or \
        (any(host == h or host.endswith("." + h) for h in BRAND_HOSTS) and not host.startswith("mcp."))


def tag(url, plugin, skill):
    parts = urlsplit(url.rstrip(".,;"))
    trail = url[len(url.rstrip(".,;")):]
    q = [(k, v) for k, v in parse_qsl(parts.query) if not k.startswith("utm_")]
    medium = HOST_PLUGIN.get(parts.hostname, plugin)  # a link to a sport's own site names that sport's plugin
    q += [("utm_source", "skills"), ("utm_medium", medium), ("utm_campaign", skill)]
    return urlunsplit(parts._replace(query=urlencode(q, safe="-_"))) + trail


def process(path):
    plugin, skill = path.parts[-4], path.parent.name
    text = path.read_text()
    count = 0

    def sub(m):
        nonlocal count
        u = m.group(0)
        if not is_brand(u): return u
        new = tag(u, plugin, skill)
        if new != u: count += 1
        return new
    text = URL.sub(sub, text)
    if "free key (no card)" not in text:
        url = tag(f"https://{SIGNUP[plugin]}/signup", plugin, skill)
        m = ANCHOR.search(text)
        if not m: sys.exit(f"{skill}: no 'Out of credits' line to anchor the free-key line")
        text = text[:m.end()] + "\n" + KEY_LINE.format(url=url) + text[m.end():]
        count += 1
    if text != path.read_text(): path.write_text(text)
    return count


if __name__ == "__main__":
    total = sum(process(p) for p in sorted(ROOT.glob("plugins/*/skills/*/SKILL.md")))
    print(f"{total} links added or retagged")
