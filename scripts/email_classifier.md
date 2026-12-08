# Email classifier - gate order (Henry's surviving ordering, 2026-12-08)

Structural gates BEFORE relevance. Henry's first version scored relevance
first and auto-replied to a Google Calendar reminder about a hand-scheduled
interview (check read From=calendar-notification@google.com, not the whole
envelope). Never anchor regexes; match substrings.

Order:
1. **Machine mail?** - local-part pattern + domain, substring-matched,
   never anchored. (noreply, no-reply, mailer-daemon, calendar-notification,
   etc. + known bulk domains.)
2. **Calendar event?** - ICS part or calendar-shaped subject.
3. **Thread already his?** - derived from the Sent folder, never a hand-kept
   list. (This catches replies-in-thread that gates 1-2 miss.)
4. **Addressed to him at all?** - whole envelope: From, Cc, ICS organizer and
   attendees.
5. **Only then: job-relevant?** - recruiter/hiring-manager language, role
   keywords, company in targets.txt.

Measured (Henry, 20 days / 733 ticks): 1,856 messages, ~99% correctly
ignored, 9 sends, 6 escalations. 60%+ caught by the two cheapest gates;
relevance gate fired 4 times in 1,856.

## Exemption roster (BEFORE any auto-send)
Introducer forwards look exactly like bulk mail. Maintain a roster of
approved sender addresses exempt from the bulk filter - Lyndsy, Henry,
recruiters Spenser has engaged, anyone he names. Add the roster before
turning sends on, or the filter eats the funnel.

## Structural rules
- **No overlapping runs.** State written at end of run + concurrent ticks =
  double-sends. Cron and manual runs must never overlap (lockfile or cron
  check).
- **Draft-and-queue by default.** Recipient-approved sends only; auto-send
  via explicit whitelist Spenser has seen.
- **Wake mechanism:** watcher queues "needs Aria" items; session drain on
  wake (Open WebUI scheduler / app notification / daily digest fallback).

## Classification tiers
- IGNORE: bulk/newsletter/machine (gate 1-2 catches most)
- LOG: anything addressed to him, non-job (gate 4)
- QUEUE: job-relevant inbound (gate 5) -> draft reply written, notified to
  Spenser for approval
- AUTO: whitelist only (Spenser-approved list, e.g. acknowledgments)