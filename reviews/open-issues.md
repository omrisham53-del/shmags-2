# Open Structural Issues

Persistent ledger for the weekly review's stale-automation sweep. Holds structural/cruft findings only -- things with no other mechanism tracking whether they've been fixed (a dead script, an orphan folder, a stale identity file). Task-shaped items (follow up on an application, a deadline) are NOT logged here; they're already correctly tracked in the relevant tracker and re-derived fresh by the review every time.

Each run: check every OPEN row against current state, flip to RESOLVED (with the date) if fixed, leave OPEN if not, append genuinely new findings. Never re-describe an OPEN row that hasn't changed -- just leave it.

| Issue | First flagged | Status | Note |
|---|---|---|---|
| `context/me.md`, `work.md`, `team.md` describe EcoTraders/Daniel/third-year-student -- all ended Aug 2026 | 2027-01-01 | RESOLVED (2027-01-01) | Rewritten to reflect graduated, independent job search |
| `routine.md` same issue -- "respond quickly to Daniel," lists university/EcoTraders as live | 2027-01-01 | RESOLVED (2027-01-01) | EcoTraders/university mentions removed |
| `context/academic_integrity_framework.md` not referenced anywhere in CLAUDE.md | 2027-01-01 | RESOLVED (2027-01-01) | Archived -- no more university assignments coming |
| `projects/energy-program/` finished but not moved to `archives/` | 2027-01-01 | RESOLVED (2027-01-01) | Moved; CLAUDE.md, today.md, routine.md, weekly-review.md pointers fixed |
| `projects/university/` finished but not moved to `archives/` | 2027-01-01 | RESOLVED (2027-01-01) | Moved; same pointer fixes, dropped from Session Start load list |
| `projects/dnd-campaign/` is an empty orphan | 2027-01-01 | RESOLVED (2027-01-01) | Deleted |
| `projects/plms-hackathon/` parked since Nov but tracker/README still read as a live hackathon | 2027-01-01 | RESOLVED (2027-01-01) | Status line added to README; open-items/eligibility checklist marked historical |
| `projects/job-search/` has several superseded files | 2027-01-01 | RESOLVED (2027-01-01) | 10 files moved to `archives/job-search-superseded-2026/` (target-map, search-directions-2026-12-27, altura-projects-brief, company-targets, preferences, UA_MANAGER_PREP, idi-outreach-email, idi-reply-draft, cv-edits-taglit-excel, application-pack-2026-12-13) |
| Blunderbook has no clear status home | 2027-01-01 | RESOLVED (2027-01-01) | Status section added to `projects/chess/tracker.md`; README points there |
| `.claude/skills/job-tracker/` + `scripts/job-tracker.py` target stale gaming/junior-analyst roles | 2027-01-01 | RESOLVED (2027-01-01) | Both archived |
| `.claude/commands/chess-explain.md` dead | 2027-01-01 | RESOLVED (2027-01-01) | Deleted |
| `references/work-pc-security/` parked since work went online-only | 2027-01-01 | RESOLVED (2027-01-01) | Kept (genuinely reusable), dormant note added to README |
| Tracked-in-git junk (2 `.pyc`, a Word lock file, a backup txt) | 2027-01-01 | RESOLVED (2027-01-01) | Removed from git |
| `scripts/sync_jobs.py` unusable -- `.env` has no `NOTION_TOKEN` | 2027-01-01 | RESOLVED (2027-01-01) | Omri decided to drop Notion entirely rather than fix the integration -- the tracker plus mobile Claude Code sessions (which already auto-sync) is the alternative. Script archived. |
| `.claude/skills/assignment/SKILL.md` references `projects/university/tracker.md` (now archived) and has no live use case -- degree is complete | 2027-01-01 | RESOLVED (2027-01-01) | Kept deliberately (future job document-writing, future MA) with a dormant note added warning that the university-specific wiring needs adapting when reused |
