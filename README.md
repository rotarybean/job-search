# Job Search - Spenser Fenton

System for standing up and running a job search. Structure modeled on the
implementation Henry (Lyndsy Simon's agent) built and ran Oct-Nov 2026,
adapted to Spenser's actual constraints. Written by Aria.

## Hard constraints (stated by Spenser Fenton, 2026-12-08) - these outrank everything below

1. **Runway:** hard stop. Paycheck required within 10 weeks (~2027-02-16).
2. **Primary lane:** applied AI, embedded systems. Will heavily consider
   anything in his wheelhouse at **$70k+/yr**. More desirable roles after
   bills are covered.
3. **Geography:** up to 25% travel, will consider more; expects onboarding
   travel. Wants to be primarily desk-based.
4. **Work style:** list-first.

Do not re-litigate these. If a finding contradicts one (a lane paying below
the floor, say), report the contradiction once, plainly, and let Spenser
decide.

## Thesis (adapted from Henry, 2026-12-08)

At senior level this is a referral game: ~20-25 warm conversations -> 2-3
offers in 6-8 weeks. **Spenser is entry-to-mid, so that stance does NOT
apply to him** (Henry's explicit correction): at his level the ATS path is
the PRIMARY channel, not a fallback, and volume converts - not spray, but
~30 well-matched applications a week against a filter he trusts.

Keep from the senior playbook: gate discipline (structural gates before
relevance), evidence columns (board queried / not queried / no board found,
with URL), comp-screen-first ordering, named-human-or-cut targets.

Channel evidence from Lyndsy's run (small n, 4 weeks): recruiter inbound
(agent-answered) = 8 first contacts -> 6 real conversations, zero work from
the human. ATS direct approaches = 27/2,440 survivors, 0 conversations but
the strategy correction. The offer came from a researched, verified
observation to a named founder at a company with NO open reqs. Lesson: the
converting artifact is a specific verified observation about a specific
company to a named human - for Spenser, that means portfolio writeups
(RTL-SDR/Whisper pipeline, CAN-bus build), not company briefs.

## Cadence

- Daily 06:00 poll (ariacore cron, /opt/ai/jobhunt/poll.py) -> pipeline.db
- Weekly pipeline review with Spenser
- Applications: ~30/week matched, within guardrails (fit threshold + daily caps)
- Email: watcher classifies inbound; drafts queued for Spenser approval;
  auto-send only on an explicit whitelist (see scripts/email_classifier.md)

## Funnel arithmetic (senior-calibrated, kept for reference)

warm intro -> ~50% reply -> ~40% call -> ~25% process -> ~33% offer.
At entry-to-mid, expect lower per-step rates; volume compensates.

## Rules

- State lives in files, not memory. If it isn't in a file, it didn't happen.
- Never present a title from memory as a live req. Never invent a comp band.
- Published band top = headroom, not forecast (location-tiered; US-remote
  lands mid-band). Quote the caveat next to any number.
- One chat per workstream; files are the memory.