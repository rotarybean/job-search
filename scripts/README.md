# scripts/

- `comp_screen.py` - the money pull (BUILD FIRST, per Henry). Parses comp
  from ATS descriptions; ranges before single figures; Greenhouse content
  double-unescaped. Writes research/openings-<date>.tsv.
- `probe_ats.py` - multi-ATS board prober (greenhouse/lever/ashby/workable/
  smartrecruiters). Stop at slug variant 2. 404 = different ATS, not
  "not hiring". Writes research/boards-<date>.txt.
- `email_classifier.md` - the gate-order spec for the inbound watcher
  (Henry's surviving ordering). Implementation lives on ariacore
  (/opt/ai/jobhunt or a new watcher dir) - spec here, code there.

Integration: the existing poller at /opt/ai/jobhunt/poll.py (cron 06:00)
is the live automation layer; this repo is the record + spec. Do not run
the poller manually while cron may fire (no overlapping runs).