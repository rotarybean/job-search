#!/usr/bin/env python3
"""probe_ats.py - probe company boards across ATS families.

Henry's rule: slug-probing past the second variant per company almost never
answers; stop at variant 2. 404 = "different ATS", not "not hiring" - fall
back to the careers page and record that. Embedded/AI reqs live on career
pages more than Greenhouse: probe Workable and SmartRecruiters too.

Usage: python3 probe_ats.py company1 company2 ...
Writes research/boards-<date>.txt (kept so the next pass doesn't re-probe).
"""
import sys, datetime, urllib.request

UA = {"User-Agent": "Aria-JobSearch/1.0"}

def probe(url):
    try:
        r = urllib.request.Request(url, headers=UA)
        body = urllib.request.urlopen(r, timeout=15).read().decode("utf-8", "replace")
        return len(body), body[:200]
    except urllib.error.HTTPError as e:
        return e.code, ""
    except Exception as e:
        return str(e), ""

def main():
    today = datetime.date.today().isoformat()
    out = f"research/boards-{today}.txt"
    with open(out, "w") as f:
        for comp in sys.argv[1:]:
            variants = [comp, comp + "bio"]  # stop at 2 per Henry
            for ats, tmpl in [
                ("greenhouse", f"https://boards-api.greenhouse.io/v1/boards/{{s}}/jobs"),
                ("lever", f"https://api.lever.co/v0/postings/{{s}}?mode=json"),
                ("ashby", f"https://api.ashbyhq.com/posting-api/job-board/{{s}}?includeCompensation=true"),
                ("workable", f"https://apply.workable.com/api/v3/accounts/{{s}}/jobs"),
                ("smartrecruiters", f"https://api.smartrecruiters.com/v1/companies/{{s}}/postings"),
            ]:
                for s in variants:
                    code, _ = probe(tmpl.format(s=s))
                    f.write(f"{comp}\t{ats}\t{s}\t{code}\n")
                    if code == 200:
                        break
                else:
                    continue
                break
    print(f"wrote {out}")

if __name__ == "__main__":
    main()