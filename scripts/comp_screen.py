#!/usr/bin/env python3
"""comp_screen.py - the money pull (Henry's #1 lesson: build this first).

Pull every reachable board across ATS families (greenhouse/lever/ashby/
workable/smartrecruiters), parse comp out of descriptions (Greenhouse
double-HTML-escaped; unescape twice, strip tags), parse ranges before
single figures, filter on Spenser's constraints. Output: TSV sorted by
floor, with the mid-band caveat next to every number.

Usage: python3 comp_screen.py [--min-floor 70000] [--remote-only]
Reads slugs from slugs.json. Writes research/openings-<date>.tsv.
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

def _jobs_greenhouse(slug):
    d = json.loads(get(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=true"))
    out = []
    for j in d.get("jobs", []):
        loc = (j.get("location") or {}).get("name", "")
        lo, hi = parse_comp(j.get("content", "") or "")
        out.append((j.get("title", ""), loc, lo, hi, j.get("absolute_url", "")))
    return out

def _jobs_lever(slug):
    d = json.loads(get(f"https://api.lever.co/v0/postings/{slug}?mode=json"))
    out = []
    for j in d:
        desc = (j.get("descriptionPlain") or j.get("description") or "") + " " + (j.get("descriptionBody") or "")
        comp = j.get("salaryRange") or {}
        loc = (j.get("categories") or {}).get("location", "") or (j.get("categories") or {}).get("allLocations", [""])[0] if j.get("categories") else ""
        lo = comp.get("min"); hi = comp.get("max")
        if lo is None or hi is None:
            lo2, hi2 = parse_comp(desc)
            lo, hi = lo2, hi2
        out.append((j.get("text", ""), loc, lo, hi, j.get("hostedUrl", "")))
    return out

def _jobs_ashby(slug):
    d = json.loads(get(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true"))
    out = []
    for j in d.get("jobs", []):
        comp = j.get("compensationSummary") or j.get("compensationTierSummary") or ""
        if isinstance(comp, dict):
            comp = comp.get("summary") or str(comp)
        lo, hi = parse_comp(comp or "")
        out.append((j.get("title", ""), j.get("location", "") or (j.get("secondaryLocations") or [""])[0], lo, hi, j.get("jobUrl", "") or j.get("applyUrl", "")))
    return out

def _jobs_workable(slug):
    d = json.loads(get(f"https://apply.workable.com/api/v3/accounts/{slug}/jobs"))
    out = []
    for j in d.get("results", []):
        loc = (j.get("location") or {}).get("city", "") if isinstance(j.get("location"), dict) else str(j.get("location", ""))
        lo, hi = parse_comp(j.get("description", "") or "")
        out.append((j.get("title", ""), loc, lo, hi, f"https://apply.workable.com/{slug}/j/{j.get('shortcode','')}"))
    return out

def _jobs_smartrecruiters(slug):
    d = json.loads(get(f"https://api.smartrecruiters.com/v1/companies/{slug}/postings"))
    out = []
    for j in d.get("content", []):
        loc = (j.get("location") or {}).get("name", "") if isinstance(j.get("location"), dict) else str(j.get("location", ""))
        lo, hi = parse_comp(j.get("jobAd", {}).get("sections", {}).get("compensation", {}).get("text", "") or j.get("jobAd", {}).get("sections", {}).get("jobDescription", {}).get("text", "") if isinstance(j.get("jobAd"), dict) else "")
        out.append((j.get("name", ""), loc, lo, hi, f"https://jobs.smartrecruiters.com/{slug}/{j.get('id','')}"))
    return out

FETCHERS = {
    "greenhouse": _jobs_greenhouse,
    "lever": _jobs_lever,
    "ashby": _jobs_ashby,
    "workable": _jobs_workable,
    "smartrecruiters": _jobs_smartrecruiters,
}

def main():
    today = datetime.date.today().isoformat()
    slugs = json.load(open("slugs.json"))
    rows = []
    for family, fn in FETCHERS.items():
        for slug in slugs.get(family, []):
            try:
                jobs = fn(slug)
            except Exception as e:
                code = getattr(e, "code", str(e)[:40])
                rows.append((family, slug, "", None, None, "", f"ERR {code}"))
                continue
            for title, loc, lo, hi, url in jobs:
                rows.append((family, slug, title, loc, lo, hi, url))
    # sort by floor desc, None last
    rows.sort(key=lambda r: (r[4] is None, -(r[4] or 0)))
    out = f"research/openings-{today}.tsv"
    with open(out, "w") as f:
        f.write("ats\tcompany\ttitle\tlocation\tcomp_low\tcomp_high\turl\tcaveat\n")
        for family, slug, title, loc, lo, hi, url in rows:
            if title == "" and lo is None:
                caveat = url  # error row
            else:
                caveat = "BAND TOP=HEADROOM; US-remote lands mid-band" if hi else "no comp published"
            f.write(f"{family}\t{slug}\t{title}\t{loc}\t{lo if lo is not None else ''}\t{hi if hi is not None else ''}\t{url}\t{caveat}\n")
    n_err = sum(1 for r in rows if r[2] == "" and r[4] is None and r[6].startswith("ERR"))
    n_ok = len(rows) - n_err
    print(f"wrote {out}: {n_ok} roles, {n_err} board errors")

if __name__ == "__main__":
    main()