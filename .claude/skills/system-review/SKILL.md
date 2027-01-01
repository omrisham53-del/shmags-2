---
name: system-review
description: Run a quarterly structural review of the whole SHMAGS 2 repo -- the deep pass that catches what weekly reviews can't see. Trigger this whenever Omri asks for a "system check" or "system review", wants to "clean up the repo" or "tidy up the folders", asks to audit external integrations/connectors/software, or says it's been a while (roughly a quarter, ~3 months+) since the last one. Also trigger if Omri is frustrated that the same stale thing keeps getting flagged by /weekly-review without ever getting fixed -- that's the signal this deeper pass is overdue. Do NOT use this for the lighter weekly cleanup ritual; that's /weekly-review. Covers folders whose real content has drifted from their stated purpose, one fact duplicated across several files instead of living in exactly one, a status change that never propagated to the files that should reflect it, and a review of connected integrations (MCP connectors, CLIs, API keys, hosting) for redundancy and risk.
---

# System Review

A quarterly, top-down structural audit of the repo, run roughly every three months. Built 2027-01-01, after the repo had gone about six months without one -- that six-month gap is a historical fact about why this skill was built, not the interval it runs on. The interval is quarterly. Distinct from `/weekly-review`: that command is cleanup and reconcile, fast and frequent; this is diagnostic and slower, done once a quarter.

## Why this exists

Weekly review flags symptoms it can see fresh each run: a stale deadline, a dead script, a file that hasn't been touched. It cannot catch drift in files that are supposed to be stable -- identity files, folder placement, the rules governing how Claude writes to the repo. Those don't get flagged because nothing about them looks new or due. They stop matching reality and nothing notices for months. The first system review (2027-01-01) found exactly that: identity files describing a job that ended in August, two finished projects still sitting in `projects/` instead of `archives/`, a dead command never removed, 22 unsorted files in one project folder.

This runs across many turns with Omri, with real decisions made along the way -- confirm before restructuring, don't guess and redo. It is not meant to be compressed into one pass.

## The five things to do, in order

### 1. Top-down folder audit

List every top-level folder (and any subfolder with enough files to matter). For each one, state its documented purpose -- CLAUDE.md's folder map is the source of truth -- and check whether the real content still matches it. Present this as one table: folder, purpose, verdict. Most folders will be fine; say so and move on. Only list a folder if its content has actually drifted from its stated purpose.

### 2. For every flagged item, find the mechanism, not just the symptom

"This file is stale" is an observation. "This file went stale because X never cascades to Y" is a diagnosis, and it is the kind of finding that prevents the same problem from recurring elsewhere. Before proposing a fix, check what behavior -- Claude's own, or the repo's structure -- allowed this, and whether other files have the same exposure. The 2027-01-01 review's actual finding was not "these four files are stale" but "status changes get narrated in frequently-touched files and never cascade to the passive ones that were supposed to reflect them" -- one mechanism that explained all four findings and pointed at one fix (a standing cascade rule) instead of four separate edits.

### 3. Check the ownership model is holding

The rule, in CLAUDE.md under "Keep the System Coherent": every fact has exactly one home, chosen by the category of the information (a decision, a status, a ranking, an identity fact) before picking a file. Look for the same fact written in more than one place. A downstream consequence of a fact is not a duplicate of it: if one project finishing changes another's ranking, that ranking change is new information belonging to the file whose job is holding rankings (`context/current-priorities.md`), written in that file's own terms.

### 4. Check the structural ledger

Read `reviews/open-issues.md`, the persistent record of structural/cruft findings. Tasks don't belong here -- they already live correctly in trackers and don't need a second home. For every existing OPEN row, check it against current state: mark it `RESOLVED (date)` if it's actually fixed, leave it unchanged if not. Do not re-describe a row that hasn't changed. Append only genuinely new findings. `/weekly-review` reads and lightly updates this same ledger every week; this quarterly pass is where it gets its deepest look.

### 5. Audit external integrations, including scheduled routines

Separately from the folder audit, list every connected integration, CLI, hosting account, and credential that touches the system. For each, check: what it is for, whether another integration already covers the same ground, and whether it carries any risk simply by being connected, used or not. Verify capability claims rather than asserting them -- if recommending one integration over another because it can do something specific, test that it actually works with a safe, reversible action before telling Omri to rely on it. The 2027-01-01 review nearly recommended the wrong option this way; a live test caught an expired token that reading the tool's schema alone did not reveal.

**Scheduled routines are part of this audit and easy to forget, since they live outside the repo's own files.** Use `RemoteTrigger` (`action: list`) to enumerate them. Two things a file-only review cannot see: a routine's stored prompt is a frozen snapshot taken at creation/update time, not a live read of the matching command file on disk -- it can drift silently even after the on-disk file is fixed, and a reference to a path that later gets moved or archived in the repo will not update itself. And a routine's prompt can contain an embedded credential (an API token pasted directly into the instructions) that never touches the repo and so never shows up in any file-based search. The 2027-01-01 review found both in the same pass: a live routine still reading a file path that had just been archived, and a disabled-but-undeleted routine holding a plaintext Notion token from May 2026. Disabling a routine does not remove an embedded credential from it -- deleting the routine does.

## Mechanics worth remembering

**Before restructuring a folder, confirm the organizing principle with Omri, not just that restructuring is needed.** A folder with 22 unsorted files needs organizing, but whether that's by structural type, by company, or by trip is his call. Propose a scheme, get it confirmed, then execute.

**When moving a file that code depends on, trace the dependency first.** Grep the actual scripts and commands for hardcoded paths, not just doc links -- a config file resolving an output directory breaks more quietly than a broken markdown link. After moving, verify the code still runs or compiles.

**Structural fixes (git mv, edits) are reversible and fine to execute directly. Integration changes that touch credentials or connections are Omri's to execute**, even when the fix is obvious.

## Style

Follow `.claude/rules/communication-style.md` throughout. In particular: tables over prose for anything with more than two items to compare. When asked for the problems only, give only the problems. State a finding and its consequence together, plainly, without hedging on something that's directly checkable. No closing summary that repeats what was already said. Watch for slogan-like phrasing in any report this skill produces -- a catchy header or a cute turn of phrase is the same kind of tell the Kill List already bans in other forms, even when it isn't one of the named patterns.
