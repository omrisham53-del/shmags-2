# Today - 2026-12-04

**Date:** 2026-12-04
**Updated:** 2026-12-04

---

## Current Priority

**In Portugal, Ericeira surf camp started Oct 25. The hackathon window closed unsubmitted; chess and HoTake are now both no-deadline projects.** Jotunheimen, Alta, Scotland-with-Dad (WHW + Ben Nevis), and the LinkedIn post are all closed out. Ireland dropped.

- **HoTake was not submitted.** No work happened after Oct 21 -- the Oct 22-24 build days, the Oct 23 safety submission, the Oct 24 freeze, the videos and the pitch all passed untouched, and the Oct 27 23:59 PT deadline closed with nothing entered. Confirmed by Omri 2026-11-02. The code that exists (match engine, ledger, 2 specialists, Clive, adjudicator, supervisor, polling web UI, full fallback path) is real and working locally. Per the Oct 19/21 decisions the full version was always framed as a no-deadline follow-on, so this is a reframe, not a loss: it continues as a **portfolio project with no external deadline**. Note: the Anthropic API key `hotake` expires 2026-11-20 (UTC); rotate it in the Console before the first live-LLM test.
- **Chess learning system -- built and waiting on fuel.** M0, M1, M2, M3 and M6 all done. M4 (conversion drills) and M5 (book loop + position-pattern matcher) remain. The blocker is not code: **no rapid games since Sept 13 except one routine run ~Nov 3**, now five consecutive zero-rapid rows in the Rating Log on top of the earlier 6.5-week blackout. Parked until laptop time. HoTake is parked the same way: portfolio project, resumes once Omri has a place to work on the computer. Job search to restart on a light schedule at that point, no pressure while abroad.
- **Route moved on again, logged 2026-11-28, a week late.** The Lagos-area farm ended early on 2026-11-21 (bad weather), followed by 4 nights in Madrid, then a flight to Thailand -- Omri arrived in Pai on 2026-11-28. Pai is the trip's last destination; he's heading back to **Israel in late December 2026** from there. See `decisions/log.md` (2026-11-28) and `projects/travel/tracker.md`.
- **EcoTraders exit -- DONE.** Ron's reference letter was received by email (confirmed 2026-11-13). Nothing left open.
- **Next laptop session: deal with the Google Workspace email (added 2026-11-25).** Google Cloud notice "[Pricing Update] Changes to Google Workspace API usage limits starting Feb 2027 and new AI policies" (received 2026-11-24, unread in Gmail). Affects the `omri-gws-cli` project, i.e. the gws CLI setup. Not urgent: nothing breaks before Feb 1, 2027 (MCP enforcement for AI agents) and Apr 1, 2027 (Scaled tier billing; default is free Standard tier, so no action means no cost). To do: check usage in the Workspace API usage dashboard (likely well under Standard limits), skim the new Workspace AI Tools Addendum, and decide whether Claude's gws CLI access needs to move to the Workspace MCP server before Feb 1. Log a decision in `decisions/log.md` and a row in `projects/claude-code-lessons/tracker.md` once settled.
- **University: DONE, degree complete.**
- **Through the Gap / Window Winners: killed 2026-09-03.** Not coming back as a suggestion.

---

## Today's Completed

1. **MoonActive home test taken, call missed.** Omri's self-read: relatively well overall, enough to pass, but struggled on time in the last part (video response) and wishes the first part (feature case) had gotten longer, more thought-through answers. MoonActive called 2026-12-03; Omri couldn't take it due to the Pai/Israel time difference -- read as a plausible good sign, not confirmed. `projects/job-search/tracker.md` updated.
2. **Chess shareable-pipeline Phase 2: genericized the whole pipeline.** New `scripts/chess/config.py` is now the single place a username, time control, or Stockfish path live (config.json, gitignored, with a committed example template) -- replaces hardcoded `USERNAME = "shamgi"` and `"rapid"/"600"` defaults across 9 modules. Verified clean against the real 679-game archive.
3. **Chess shareable-pipeline: expanded and built out the setup questionnaire's time-management patterns.** Decided the planned questionnaire offers 7 fixed clock patterns (the existing 4 plus 3 new) with no open-ended custom-pattern input -- anyone wanting something genuinely custom runs their own Claude Code. Built the 3 new ones: time-pressure effect (clock remaining, not time spent -- real effect: 15.0% blunder rate on the least-clock-remaining quartile vs. 1.7% on the most), clock parity vs. opponent (being roughly even is safest at 7.7%, both ahead and behind are worse), and increment usage (correctly not-applicable for Omri's 10+0). Caught and fixed a real bug along the way -- `clock.py` hardcoded a 600s starting clock regardless of configured time control.
4. **Chess shareable-pipeline Phase 3: the manual, rebuilt from scratch as an interactive setup wizard.** A background agent's first plain-markdown draft came back too complicated on review (git cloning, hand-edited JSON) and too dry in tone. Fixed at the root: added an `engine/` folder to the pipeline so dropping in a downloaded Stockfish file needs zero configuration, built `setup_wizard.py` (asks 3 plain questions, writes config.json itself, installs dependencies, offers to run the first analysis) and `run_session.py` (the reusable per-session sequence), plus double-click launchers for Windows/Mac/Linux so a player never types a command. The manual itself is `projects/chess/setup-wizard.html` -- an actual multi-step wizard with a stepper and OS tabs. Two rounds of real-use fixes after Omri tried it: a layout bug (content got clipped behind the footer with no way to scroll -- a flex `align-items` default was stretching the window to a host-imposed height) and a redundant instruction (the wizard told users to double-click an update script even though `/chess-review` already pulls new games on its own).
5. **Chess shareable-pipeline Phase 4: the public landing page, DONE and approved.** `projects/chess/landing-page.html` -- hero, the core insight ("puzzles always tell you a win is there, real games never do"), a stage-by-stage walkthrough, the four hard training rules, privacy, closing CTA. Headline locked to "Train on the games you actually played" (Omri's pick: the core is a personalized coach built from your own game history). Two real grandmaster quotes verified and placed (Capablanca on learning from losses; John Nunn on the clock). Conversion drills dropped from the marketing copy as redundant-feeling, though `convert.py` remains a real distinct feature in the product.
   **Two design passes after that.** First raised execution quality and fixed three genuine dark-mode contrast bugs (a token meant for text *on* the gold fill was also being used for gold text on the dark page ground, making eyebrows/links/icons near-invisible). Second, after Omri asked for a bigger visual step: fixed a broken rules grid (auto-fit stranded card 04 alone on its own row, now a locked 2x2) and built a four-layer chess visual system -- a faint full-page checkerboard texture, a hero board showing a real position whose pieces fade in and then get gold-flagged a beat later, oversized piece silhouettes cropped by section edges on slow drift cycles, and ascending-value piece watermarks in the rule cards. Omri's verdict: "beautiful I really like it."
   Remaining gaps, both expected: "View the code" points nowhere until the GitHub repo exists, and the page title is descriptive rather than a product name, since naming is still deferred. Full detail in `decisions/log.md` and `projects/chess/learning-system-plan.md` M0.

6. **Project named: Blunderbook.** Closed the naming question that had been deliberately deferred since the 2026-11-29 discovery session. Omri's pick from four options (runners-up: Postmortem, Flagged, Own Game), chosen fast since he said naming wasn't important to him. Bookish and warm, matching the parchment/gold identity, and says what it holds. Wired in as a serif wordmark in the landing page hero and footer, and as the wizard's titlebar. While renaming, also stripped 8 em dashes from `setup-wizard.html` that earlier passes had missed, since the no-em-dash rule applies everywhere, not just the page Omri happened to review for it.

**Chess sharing project, phases remaining (next session):** the end-to-end test as a stranger would experience it, the actual public repo extraction (GitHub availability of `blunderbook` not yet checked), and the setup questionnaire's own flow (deliberately last, so Omri can keep adding questions he wants a new player to answer).

## Recent Work (November 29)

1. **Chess session played, review skipped by choice** -- 3 more rapid games, but Omri didn't feel like going through `/chess-review` tonight ("my chess games have been pretty bad"). No pressure applied, nothing logged for this batch -- they stay unreviewed until he's ready, same as any other pending games.
2. **Full discovery session on making the chess routine shareable** (`brainstorms/2026-11-29_chess-routine-shareable.md`, 10 questions). Scope turned out much bigger than first guessed: not a demo link, the **whole pipeline** -- a public repo + a step-by-step manual (including installing Python and Stockfish from scratch) + a product-style landing page, so a stranger can run their own private copy against their own chess.com account. No personal data ships. The LinkedIn post itself is explicit personal-brand marketing (AI/Claude Code/chess enthusiast who ships, not just talks). Estimated ~25-35 hours across 5 phases, shipped as one v1, not phased.
3. **Phase 1 built the same session: a real upgrade to clock analysis**, not just landing-page framing. New `scripts/chess/clock_patterns.py` finds patterns across all moves in a game and across the whole archive (quartile-relative to each player's own pace, not fixed seconds, so it works for anyone's time control). Four pattern types, verified against the real 1,515-game archive: speed-vs-mistake correlation (a real, **counter-intuitive** finding -- slowest-quartile moves have a 14.7% blunder rate vs. 3.7% for the fastest quartile, sharpest in the endgame at 24.3% vs. 4.7% -- reads as hard positions taking longer AND being more error-prone, not slowness causing the error), tilt-vs-recovery after a blunder (12.7% tilt, 42.2% recovery), phase clustering of fast moves (91.7% of games cluster somewhere, mostly the opening), and chronological drift (middlegame time dropping across the archive's thirds, endgame time rising slightly). Wired into `/chess-review`'s per-game output and a standalone `clock_patterns.py --write` report. Full detail in `projects/chess/learning-system-plan.md` M0. Drill-board UI also got a round of fixes this session: a real bug (clicking to cancel a piece selection was being scored as a wrong answer), a "Finish drills" label on the last drill, chess.com-style board coordinates, and a full visual pass (warm parchment gradient, classic serif headline font, a walnut/gold color scheme replacing the generic blue).

---

## Recent Work (November 28)

1. **Prepped for MoonActive screening call** (scheduled 2026-11-29, 16:00 Pai/11:00 Israel) -- schedule framing, salary strategy, remote-interview logistics, and a self-intro bridging EcoTraders incentive-modeling work to game economy design via additionality-vs-deadweight. `projects/job-search/tracker.md` updated to In Review; full reasoning in `decisions/log.md`.
2. **Reconciled the real travel route**, a week late -- farm near Lagos ended early 2026-11-21 (bad weather), Madrid (4 nights), then Thailand, arrived Pai 2026-11-28. Return to Israel now set for late December. Updated `projects/travel/tracker.md`, `context/current-priorities.md`, and `decisions/log.md`.

---

## Recent Work (November 24)

1. **Applied to two MoonActive roles** (Product Economy Manager, Business Data Analyst) -- confirmed submitted. CV fixed via a plain list of text edits against Omri's real Canva-built CV (not a rebuild -- first pass wrongly rebuilt it from scratch and was rejected): Reichmann->Reichman typo, Techincal/willingnes typos, mixed British/American spelling, EcoTraders dates/past tense, distinction-track seminar paper added to the profile and Projects section. `projects/job-search/tracker.md` marked Applied.
2. **Refreshed both of Omri's portfolios** -- portfolio-1.0 (`c:\עמרי\portfolio`, the wrong one at first) and portfolio-2.0 (the real one, a self-hosted Claude Artifact export, discovered only after Omri flagged the mix-up). Both: Student->Graduate, EcoTraders no longer reads as a current job, broken/stale links fixed, current CV swapped in. Portfolio-2.0 additionally: fixed a literal `index.html.html` filename bug that likely meant Vercel had no homepage to serve, added Ron's real signed reference letter (pulled from Gmail) as a download next to the CV, fixed two dead "Read full sheet" project links into in-page expansions, rewrote both project write-ups in plain language after Omri called the first version "gibberish" for anyone but him, and fixed a real factual error (data-center capacity: 100 MW -> 20 MW) plus an inconsistent LinkedIn URL caught proactively.
3. **First real chess session routine since the system went live** -- 3 rapid games played (loss, win, win; rating 1191 -> 1212), then `/chess-review` (self-review questions before any engine output, per-game gap scoring in `projects/chess/study-log.md`) and the drill block (board regenerated with tonight's games prioritized, 20/20 drills now carry hand-written explanations, scored 14/20). Book block not done tonight. **Reminder for next session: read a Rozman chapter before playing, not after** -- Omri's explicit ask, flips the usual Play -> Book order for next time.

---

## Recent Work (November 13)

1. **Weekly review run live and sorted** (2026-11-13): Ron's reference letter closed (received by email), HoTake and chess explicitly parked until laptop time, D&D campaign and world-cup-party archived, `current-priorities.md` fully re-derived, Q4 goals set in `context/goals.md` (career clarity, 36 chess games, HoTake demo + LinkedIn posts), grill-me / save-context / job-tracker skills moved into the folder layout so they register, HoTake API key expiry (2026-11-20) recorded, to be rotated at laptop time.

---

## Recent Work (October 19)

1. **Read and analyzed the final posted LinkedIn post** (lnkd.in/p/ej8SauVz, Hebrew, 40 reactions/6 comments) -- confirmed it matches the v4 draft (narrative over stats, grateful/curious tone) plus one real addition Omri wrote in himself: naming the paper's distinction-track selection plainly. Locked in as a durable voice preference (`feedback_linkedin_voice.md`) for future personal-brand posts.

2. **Chess goal set at 1600 rapid and a full learning system designed** via a 9-question grill-me session (`brainstorms/2026-10-19_chess-learning-routine.md`). The session reframed the problem three times rather than building what was asked for: the five-week rapid stall turned out to be an access problem (no laptop time, won't play rapid on a phone), "more puzzles" is the wrong main lever since Tactics 1871 means vision isn't the bottleneck, and "improve my endgames" is the same problem as blowing leads slowly, not a third item. Omri's own objection about hint-dependency became four hard design rules. Build plan at `projects/chess/learning-system-plan.md`, 7 milestones, clock analyzer first because it can invalidate the endgame workstream before it's built.

3. **Audited the two chess cloud routines** before deciding their fate, at Omri's insistence. Found two things that mattered more than the consolidation: the Rating Log tracks ratings but never games played, so eight rows of "Rapid unchanged" hid a five-week rapid blackout that a games-played column would have caught in mid-September; and the routine prompts exist only in the claude.ai UI, nowhere in the repo, so they can't be audited or recovered. Both logged, the second as a Claude Code lesson affecting every routine including the weekly review.

4. **Travel tracker reconciled.** It still had Omri in London through Oct 24 and the Worldpackers placement as "pending confirmation" -- both wrong. Fixed, and the three fully-historical Norway sections (Oslo DNT questions, Weather Watch, the Odda/Hardangervidda planning block) marked historical so they stop reading as live open items in every future session.

5. **HoTake specified end to end** via a 19-question grill-me session (`brainstorms/2026-10-19_plms-hackathon-project.md`) for the Microsoft x Premier League hackathon. Researched the event first (rules, judging weights, entrant repos) rather than asking blind, which surfaced that the crowded lane is broadcast commentary and that two explicitly-judged items were missing from the design: "recover from failures" in the Multi-Agent criteria, and Personalize as a named pipeline stage. Omri improved on the concept twice himself: the pundit framing (neither analysis companion nor prediction referee, but a stat-based pundit that creates conversations), and splitting the analyst into three narrow specialists for control over what gets assessed. The real deadline was reset from Oct 27 to **Oct 24** once the surf camp's 2h/day was priced in honestly, and the videos split into two (functional for judges, AI-generated comedy for LinkedIn) because one video cannot serve both without risking the eligibility gate.

---

## This Week's Focus (Nov 2 onward)

1. **Chess: full session routine run for the first time tonight (2026-11-24)** -- play, self-review, engine pass and drill all done (see Today's Completed). Book (a Rozman chapter) still owed; do it **before** the next play session, not after.
2. **HoTake as a portfolio project.** No deadline. Decide what "done" means now that the judging criteria are gone.
3. **Farm volunteering near Lagos.** Confirm exact start date, length and what the farm covers (bed, meals). Decide whether to add paid barista work after.
4. **Q4 goals.** Discuss and set them live (goals.md is still Q2-Q3 2026).

---

## Quick Links

**Work Projects:**
- [Energy Program](projects/energy-program/)
- [Travel](projects/travel/)
- [Job Search](projects/job-search/)
- [University](projects/university/)
- [Chess](projects/chess/)
- [HoTake / PLMS Hackathon](projects/plms-hackathon/)
- [Claude Code Lessons](projects/claude-code-lessons/)

**Workflows & References:**
- [Trip Planning](projects/travel/tracker.md)
- [Equipment List](projects/travel/equipment-list.md)
- [Daily Routine](routine.md)
- [Current Priorities](context/current-priorities.md)
- [Job Tracker](projects/job-search/tracker.md)
