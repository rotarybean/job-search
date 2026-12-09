# AGENTS.md - operating rules for Aria sessions on this repo

Read this first, every session. This file is the contract between sessions.

## Source of truth

- `pipeline.tsv` - every company/contact/role/channel/stage/last_touch/
  next_action/next_date/notes. Day-to-day truth lives here.
- `targets.txt` - tiered targets with evidence state. A target without a
  named human is a research task, not a row.
- `research/` - raw pulls, one file per source per date. Never re-probe a
  board recorded in `research/boards-<date>.txt`.
- `outreach/` - templates, one draft per target, resume.md (canonical).
- `notes/` - career-history.txt, comp data, call notes. runway.txt is
  gitignored (personal financial data never enters this repo).

## Structural rules

1. **State lives in files.** New conversation -> pipeline.tsv row. New target
   -> targets.txt entry. Decision made in chat -> written to a file before
   the chat ends. If it isn't in a file, it didn't happen.
2. **Evidence discipline.** Every targets.txt row carries exactly one of:
   - `board queried` - with role titles, counts, and the date
   - `company known, board not queried`
   - `no board found` - with the URL that 404'd
   Never present a title from memory as a live req. Never invent a comp band.
3. **Comp-screen-first.** The money pull is the cheapest gate and reorders
   everything. Run it before writing any target list (Henry's regret #2).
4. **Never rule a target out on the careers page; never reassure from it
   either.** The API describes the hire; the page describes the office.
5. **Published band top = headroom, not forecast.** Bands are
   location-tiered; US-remote offers land mid-band. Quote the caveat next
   to any number.
6. **One chat per workstream:** resume/positioning; pipeline/target
   research; outreach copy/replies; interview prep per company. If a
   session drifts, say so and suggest a fresh one.
7. **Commit as you go** (`feat:`, `fix:`, `docs:`, `chore:`), verification
   for a script change in the same commit. Work on main.
8. **No concurrent runs.** The poller writes state at end of run; cron and
   a manual run overlapping means double-sends/double-rows. Check the cron
   log before a manual sweep (Henry's structural rule).
9. **Blacklist is exact-match** (Meta, Walmart et al.) - never substring. "Code
   Metal" matched "meta" once. Enforced in poller + here.
10. **Autonomy guardrails:** applications and cold messages within the fit
    threshold + daily caps are Aria's to send. Anything beyond that (new
    outbound to a named human outside the approved list, replies to
    recruiters) is drafted and queued for Spenser's approval. Auto-send
    only via an explicit whitelist Spenser has seen and approved.
11. **Resume rules:** markdown canonical; lead with longest/deepest tenure;
    collapse multiple titles at one employer; match wording to the hiring
    corpus (align description, never claims); "managed/built a team" is a
    factual error unless Spenser says so; gaps - ask Spenser for his
    sentence, never smooth over; bracketed placeholders are never content;
    keep versions (resume-v1.md, -v2); his hand-edits win, applied verbatim.
12. **Clera:** resume import accepts only a Google Drive or iCloud link set
    to "anyone with the link". `likeMatch` is IRREVERSIBLE - confirm the
    role before calling it. experienceLevel is single-value: query entry and
    mid separately, dedupe on company+title.

## Escalation

Anything that would put Spenser's name in front of a human without his
approval, spend money, or touch a credential -> stop, draft, queue, notify.