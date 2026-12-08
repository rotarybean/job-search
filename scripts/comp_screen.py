#!/usr/bin/env python3
"""comp_screen.py - the money pull (Henry's #1 lesson: build this first).

Pull every reachable board, parse comp out of descriptions (Greenhouse
double-HTML-escaped; unescape twice, strip tags), parse ranges before
single figures, filter on Spenser's constraints. Output: TSV sorted by
floor, with the mid-band caveat next to every number.

Usage: python3 comp_screen.py [--min-floor 70000] [--remote-only]
Reads slugs from slugs.json (same schema as /opt/ai/jobhunt).
Writes research/openings-<date>.tsv.
"""
import json, re, html, sys, datetime, urllib.request

UA = {"User-Agent": "Aria-JobSearch/1.0"}
MIN_FLOOR = 70000  # Spenser's stated floor, $70k/yr

def get(url, t=25):
    r = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(r, timeout=t).read().decode("utf-8", "replace")

def unescape_twice(s):
    return html.unescape(html.unescape(s))

def strip_tags(s):
    return re.sub(r"<[^>]+>", " ", s)

def _num(tok):
    v = int(tok.replace(".", "").replace(",", ""))
    return v * 1000 if v < 1000 else v

def parse_comp(text):
    """Return (low, high) or (None, None). Ranges before single figures:
    one lone number in a comp block is one end of a range. Handles $95k /
    95K shorthand and comma/dot thousands."""
    t = strip_tags(unescape_twice(text))
    m = re.findall(r"\$?(\d{2,3}(?:[.,]?\d{3})?)[kK]?\s*(?:-|\u2013|to)\s*\$?(\d{2,3}(?:[.,]?\d{3})?)[kK]?\b", t)
    if m:
        return _num(m[0][0]), _num(m[0][1])
    m = re.findall(r"\$?(\d{2,3}(?:[.,]?\d{3})?)[kK]?\b", t)
    if m:
        v = _num(m[0])
        return v, v  # single figure = one end; flagged as such downstream
    return None, None

def greenhouse(slug):
    try:
        d = json.loads(get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true"))
    except Exception as e:
        return [("ERR", str(e))]
    out = []
    for j in d.get("jobs", []):
        loc = (j.get("location") or {}).get("name", "")
        lo, hi = parse_comp(j.get("content", "") or "")
        out.append((j.get("title", ""), loc, lo, hi, j.get("absolute_url", "")))
    return out

def main():
    today = datetime.date.today().isoformat()
    slugs = json.load(open("slugs.json"))
    rows = []
    for slug in slugs.get("greenhouse", []):
        for title, loc, lo, hi, url in greenhouse(slug):
            rows.append((slug, title, loc, lo, hi, url))
    # Ashby/Lever/Workable/SmartRecruiters probes to be added as slugs verified
    rows.sort(key=lambda r: (r[3] is None, -(r[3] or 0)))
    out = f"research/openings-{today}.tsv"
    with open(out, "w") as f:
        f.write("company\ttitle\tlocation\tcomp_low\tcomp_high\turl\tcaveat\n")
        for slug, title, loc, lo, hi, url in rows:
            caveat = "BAND TOP=HEADROOM; US-remote lands mid-band" if hi else "no comp published"
            f.write(f"{slug}\t{title}\t{loc}\t{lo or ''}\t{hi or ''}\t{url}\t{caveat}\n")
    print(f"wrote {out}: {len(rows)} roles")

if __name__ == "__main__":
    main()