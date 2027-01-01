Run Omri's weekly review. This is the cleanup + reconcile ritual that keeps the second brain from accumulating stale weight. Do it in order and keep the final report tight.

## 1. Reconcile today.md

- Read `today.md`. If "Today's Completed" has items from a past date, clear it -- today.md holds only Current Priority, This Week's Focus, and today's own completed items. It does not hold a narrative history (that belongs in the relevant project tracker, or `decisions/log.md` if it was a real decision). If you find a "Recent Work" block that predates this rule, that's a one-time migration: check each item against the ownership model (status -> its project's tracker; a real decision -> `decisions/log.md`) and remove it from today.md once moved, rather than archiving it wholesale.

## 2. Priorities re-derivation (not a status patch)

This replaces a simple "does this still look right" skim. The failure mode this guards against: patching status text inside the same old buckets while a priority quietly dies, changes character entirely, or a new one never gets added at all (see `decisions/log.md` 2026-07-10 for the concrete example that prompted this).

- Read `context/current-priorities.md`, `context/goals.md`, `decisions/log.md` (entries since the last review), and today.md's "Recent Work" sections since the last review.
- For each priority currently listed: look for supporting evidence in that window (decision log entries, today.md work items, relevant tracker/project activity, git log commits touching that project's folder). No evidence in ~3+ weeks -> flag as **possibly stalled/dead**, not just "check on this."
- Scan the decisions log and today.md for recurring projects/themes that AREN'T in `current-priorities.md` at all -> flag as a **possible missing priority**.
- Watch for a priority whose stated framing contradicts what recent decisions/today.md entries actually say (e.g. file still says "paused for logistics" but decisions show it's actually a full direction change) -> flag as a **character mismatch**, not just "stale."
- This step only flags. The cloud run is non-interactive and cannot ask Omri which way to resolve a mismatch — never rewrite `current-priorities.md` or `goals.md` unattended. Full re-derivation happens live with Omri; this step's job is making sure he doesn't go long without knowing it's needed.

## 3. Deadline radar

- Read `projects/job-search/tracker.md`, `context/goals.md`, and today.md. (University and energy-program are both finished and archived -- no live deadlines there.)
- List every dated deadline. Flag: (a) anything past-due still marked open, (b) anything due within 7 days, (c) any goal milestone whose date has slipped.
- Convert relative dates to absolute against today's date.

## 4. Job-search hygiene

- In `projects/job-search/tracker.md`, find every application in "Applied" or "In Review" status.
- Flag any with no status change in 7+ days as a follow-up candidate. List them with how many days stale.
- If the tracker/current-priorities.md indicates the search is paused/deprioritized (e.g. for travel), skip nudging entirely and just note the pause is still in effect — don't manufacture urgency around a deliberately paused search.
- Do not draft or send anything. Just surface the list.

## 5. Stale-automation sweep (the anti-cruft check, persistent)

This is the step that prevents the mess this ritual was built to fix. It has a memory now -- `reviews/open-issues.md` -- so it stops re-discovering the same dead script three times with nobody ever fixing it.

- Read `reviews/open-issues.md` first. For every row marked OPEN, check it against current state: has it actually been fixed since it was logged? If yes, flip it to `RESOLVED (YYYY-MM-DD)`. If no, leave the row exactly as it is -- do not re-describe or re-word an unresolved item, that's what created the repeat-flagging problem in the first place.
- Then do a fresh sweep for genuinely new findings: check `scripts/`, `.claude/skills/`, `.claude/commands/`, `.claude/agents/`, and `projects/*/` against the folder map and how they're actually used. Flag anything abandoned (a script that hasn't run, a skill with no recent invocation, duplicate artifacts, empty or orphaned folders, a finished project still sitting in `projects/` instead of `archives/`, a `context/` file describing a state that no longer holds).
- Cross-check the memory index `C:\Users\User\.claude\projects\c-------Shmags-2\memory\MEMORY.md`: flag any memory describing a system that no longer exists.
- Append only the genuinely new findings to `reviews/open-issues.md` as new OPEN rows (with today's date). Do not touch rows that already exist and are unchanged.
- This step reads and writes the ledger file directly -- that's a safe, reversible text edit, not an archive/delete action. Do NOT archive, delete, or rewrite any other file without confirming with Omri first (except the today.md "Today's Completed" clear, which is a no-brainer).

## 6. Report

Output a tight review, skipping empty sections:

- **RECONCILED:** what changed in today.md
- **PRIORITIES:** stalled/dead priorities, possible missing priorities, character mismatches (see step 2) -- this is a standing flag list, not a rewrite
- **DEADLINES:** past-due / due-soon / slipping (each with a date)
- **FOLLOW-UPS:** stale applications worth a nudge (skip if search is paused)
- **CRUFT FLAGGED:** from `reviews/open-issues.md` -- how many rows resolved this run, the still-OPEN rows (one line each), and any genuinely new ones just added. Do not repeat the full history, just the current state of the ledger.

Then ask which still-open cruft to act on, and stop.

## Style

- No emojis, no em dashes, bullets over prose (per communication-style.md).
- Make the safe fixes automatically (today.md reconcile). Everything destructive or judgment-heavy gets confirmed first.
