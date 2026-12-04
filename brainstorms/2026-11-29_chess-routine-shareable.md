# Chess routine, shareable: Brainstorm / Discovery Notes

Date: 2026-11-29 · Goal: figure out exactly what "make the chess routine shareable" means to Omri -- scope, privacy, hosting, purpose -- before any build work starts.

## Summary / key decisions

**What ships:** the whole pipeline, not just the drill board -- a public GitHub repo (code + manual + landing-page source), fully genericized with zero personal data, that anyone with Claude Code can clone and point at their own chess.com account. Everyone's data stays theirs; nobody gets access to anyone else's.

**The manual** walks a reader through from scratch -- installing Python and Stockfish included, not assumed -- through first run and generating their own drills.

**A public landing page** (deployed, e.g. Vercel) presents the pipeline like a product: scroll through stages, with download/manual links. Core stages: pull your games -> clock-usage patterns (upgraded, see below) -> find your real mistakes (engine detection) -> test yourself first (self-review) -> drill your own blunders -> conversion drills. The book/concept pattern-matcher (M5) is an optional/stretch stage for people who want to blend chess-book reading in.

**Real scope addition, not just copy:** the clock-analysis stage needs a genuine upgrade from "flag the single longest/fastest move" to detecting timing patterns across all moves in a game and across games -- undesigned, needs its own pass on `scripts/chess/clock.py`.

**v1 = everything together**, no phased ship. Rough estimate: ~25-35 hours of real work (clock upgrade ~4-6h, genericizing the pipeline ~4-6h, the manual ~4-6h, the landing page ~6-10h, visuals + end-to-end test ~4-8h) -- several sessions over 1-3 weeks, not a rush.

**Why:** the LinkedIn post is personal-brand marketing -- establishing Omri as an AI/Claude-Code/chess enthusiast who ships real capability, not just a user of tools, while giving away something genuinely useful. Naming/branding for the repo and site is deliberately deferred to the build session.

## Q&A log

### Q1 - scope: what exactly gets shared
- Asked: Drill board alone as a demo? The whole pipeline as something others set up for themselves? Or a write-up of the system with the drill board as proof-of-concept?
- Captured: **The whole pipeline.** Omri wants to give people the opportunity to set the same thing up with their own Claude Code (or similar platform) and duplicate it for themselves -- customizable to their own gameplay and whatever they personally want to work on. This is bigger than "a demo link" -- it's a reusable system others adopt and run against their own chess.com account, not something hosted once for everyone to click into with Omri's data.
- Flags: none yet.

### Q2 - distribution format
- Asked: public repo they clone and run locally with their own Claude Code + chess.com account + local Stockfish? Or a Claude Code skill that walks them through generating their own repo?
- Captured: **Public repo, Omri's recommendation confirmed.** Same pattern as the HoTake/portfolio-2.0 precedent -- a repo containing the scripts plus a guide, each person runs their own copy against their own chess.com data. On top of that, Omri wants it delivered with **a manual that goes with them step by step and makes sure they can do it on their own** -- the guide isn't optional polish, it's the actual deliverable alongside the code.
- Flags: none yet.

### Q3 - technical floor of the manual's audience
- Asked: assume they already have Claude Code and start the manual there, or assume less and also walk through installing Python and Stockfish?
- Captured: **Walk them through installing Python and Stockfish too.** The manual starts further back than "clone and point Claude Code at it" -- it should not assume those two dependencies are already in place.
- Flags: none yet.

### Q4 - personal data in the public repo
- Asked: ship clean with no personal data (each person points it at their own account) and separately keep a hosted demo of Omri's own drill board, or something else?
- Captured: **Ships clean, no personal data, no exceptions.** Omri rejected the "keep a hosted demo with my data" half of the recommendation -- "anyone that sets it up directs it to their account, and doesn't get access to other's." The core principle: the whole point of this system is that it's personal and customizable to each player, so nothing in the shared repo should carry Omri's (or anyone's) actual games, blunders, or ratings. This reframes the earlier Q2 recommendation slightly -- not "repo + separate demo," just the clean repo and manual.
- Flags: whether a public demo/screenshot of the drill board still appears *in the LinkedIn post itself* (not hosted, just shown) is still open -- see Q5.

### Q5 - how the post shows what this looks like without a live demo
- Asked: a screenshot/screen-recording in the post itself, or a sample-data mode built into the repo?
- Captured: **Both a post-level visual AND a new piece of scope: a landing page.** Omri wants (a) a few screenshots for the LinkedIn post itself, plus (b) a standalone webpage that presents the whole pipeline like a product -- a landing page the viewer scrolls through, walking stage by stage through the pipeline, with download links and the manual (how to actually install and build the pipeline yourself) embedded/linked from it. This is bigger than the original "repo + manual" scope from Q2 -- there's now a third deliverable sitting between the LinkedIn post and the GitHub repo.
- Flags: what the landing page's stage-by-stage content actually is (which stages, how much detail, screenshots per stage?), where it's hosted, and how it links out to the repo/manual -- see Q6 onward.

### Q6 - which stages appear on the landing page
- Asked: proposed a simplified 4-stage core loop (pull games / find real mistakes / test yourself first / drill your own blunders), asked whether to add clock analysis, conversion drills, or the book pattern-matcher as extra (optional) stages.
- Captured: **Clock analysis is universal, stays core, and needs to get smarter -- not a landing-page-only decision, a real system change.** Omri's read: clock usage is an important element of the game for everyone, just in different ways person to person, so it should stay as a core analyzed stage rather than drop to optional. But the current version (M0 -- "where did you burn the most time / move fastest") is too narrow. He wants it to **identify patterns in the timing of all moves across a single game, and across different games** -- not just flag the single longest/shortest move. This is a real enhancement to `scripts/chess/clock.py`, not just new copy for the landing page -- it changes what the system actually detects, for Omri's own use too.
- **M5 (the book/concept pattern-matcher) stays optional/stretch** -- framed as a bonus for people who read chess books and want to blend that study with the routine, not part of the core loop.
- **M1-M4 (engine detection, self-review, drills, conversion drills) all stay core**, as originally scoped.
- Flags: the clock-analysis enhancement itself is unbuilt scope (needs its own design pass on what "patterns across moves and games" actually means concretely) -> Omri/build session, separate from this discovery conversation. Also open: whether to build that enhancement before or alongside the sharing package.

### Q7 - where it all lives
- Asked: confirm the pattern -- one public GitHub repo holds the code + manual + landing-page source, landing page deployed publicly (e.g. Vercel) with links out to the repo and the manual.
- Captured: **Confirmed, matches what Omri is picturing.** Same shape as the HoTake/portfolio-2.0 precedent -- separate public repo, outside SHMAGS 2, no personal second-brain content crosses over.
- Flags: none.

### Q8 - v1 scope: everything together, or leaner first ship
- Asked: ship repo + manual + landing page together as v1 with the clock enhancement as a separate later pass, or something else?
- Captured: **Ship everything together -- repo, manual, landing page, AND the smarter clock analysis, all as one v1.** Omri pushed back on splitting the clock enhancement out, and asked directly whether it's actually a big lift, plus wants a real timeframe estimate for the whole thing. No stated rush ("I don't need to rush this"), but he wants a number to plan against.
- Flags: none -- answered directly below rather than deferred, since he asked for an estimate in the same turn.

### Estimate given (not a question, a direct answer to Q8's follow-up)
Rough breakdown, in hours of actual focused work (not counting however many real-world sessions it takes to find that many hours):
- **Clock-analysis enhancement (cross-move, cross-game timing patterns): ~4-6 hours.** Actually one of the smaller pieces -- the underlying data (per-move time_spent, phase, and cp_loss) already exists in the database from M0/M1, so this is a new analysis/aggregation pass over existing tables, not a new data pipeline.
- **Genericizing the pipeline for a stranger's machine** (removing Omri's hardcoded paths/account, making Stockfish path configurable, stripping personal data, generalizing the self-review skill/command): ~4-6 hours.
- **The manual** (Python + Stockfish install per-OS, clone, configure, first run, generating your own drills), written and actually walked through once end to end: ~4-6 hours.
- **The landing page** (scrolling, stage-by-stage, screenshots, download/manual links, deployed publicly): ~6-10 hours -- the single biggest piece, similar scope to other landing pages/decks already built.
- **Screenshots/visuals for the post and the page, end-to-end test of the whole setup as a stranger would experience it:** ~4-8 hours combined.
- **Total: roughly 25-35 hours of real work**, which at a few hours per session is more like several sessions spread over 1-3 weeks depending on how much laptop time actually lands, not a single sitting.
- Flags: this is a rough estimate, not a committed plan -- actual sequencing/build plan is a separate step once the grill is done.

### Q9 - what the LinkedIn post is actually meant to achieve
- Asked: completeness backstop -- naming/branding, what the post should achieve, who it's really for.
- Captured: **Personal-brand marketing is the real goal.** In Omri's words: he wants the post to establish him as an enthusiast of AI, Claude Code, and chess, and to show he's developed real capabilities -- then sharing them publicly, to help others and give them a genuinely good chess-learning tool. So the post is doing double duty: it's a portfolio/identity piece (AI-fluent builder, not just a user) and the tool itself needs to be real enough that "giving people a good tool" is true, not just a claim. This matches (and reinforces) the existing `feedback_linkedin_voice` preference -- narrative and credentials stated plainly, not hype -- and ties directly to his Q4 2026 goal of a chess-routine LinkedIn post (`context/goals.md`).
- Flags: naming/branding for the repo and landing page still untouched -- asking next.

### Q10 - naming/branding
- Asked: does the repo/landing page need a name now, or defer?
- Captured: **Deferred on purpose.** Omri wants naming options floated once the project is actually being built, not during discovery.
- Flags: none -- this is a deliberate deferral, not an unresolved question.

## Continuation, 2026-12-04: setup questionnaire's time-management section

### Q11 - personalizing which clock patterns a player sees
- Asked (by Omri, reviewing Phase 1): wants the setup questionnaire (a new piece -- the thing a stranger fills out when first configuring their own copy) to have a time-management section built around the Phase 1 patterns, plus more patterns if there are good ones, plus a way for the player to introduce a pattern they've personally noticed.
- Captured: **7 patterns total, no open-ended custom pattern input.** The existing 4 (speed-vs-mistake, tilt/recovery, phase clustering, chronological drift) plus 3 new ones found by reviewing what the data can already answer but nothing checks yet:
  - **Time-pressure effect** -- bucket moves by how much clock was *left* (not how long the move took), check blunder rate and severity per bucket. Catches the classic "falls apart under a minute" pattern, which the existing speed-vs-mistake check can't see since that one only looks at time spent on the current move.
  - **Clock parity vs. opponent** -- chess.com's PGN logs both players' clocks already. Compares whether the player is typically ahead or behind their opponent's time at the same point, and whether being behind correlates with worse results.
  - **Increment usage** -- only shown/relevant for players on a time control with increment (not Omri's own 10+0); whether they bank or burn it.
  - Omri's own catch: a "time-trouble decay curve" idea he floated turned out to be the same check as time-pressure effect (same bucket-by-clock-remaining mechanism, just describing the output as a curve shape instead of a rate) -- merged into one pattern rather than building two near-duplicates.
- **Custom pattern input explicitly dropped.** The earlier-discussed mechanism (player describes a hunch in plain English, Claude maps it onto existing signals like clock remaining/phase/capture-or-check/color at setup time) was scoped out -- Omri's call: the shipped pipeline should not depend on open-ended, LLM-interpreted input. If someone wants a genuinely custom pattern, they run their own Claude Code against their own copy of the code, the same way this whole project gets built. The questionnaire ships with a fixed menu of 7 toggleable patterns, nothing more.
- Flags: **built 2026-12-04**, verified against the real archive. Full detail in `projects/chess/learning-system-plan.md` M0 and `decisions/log.md`. Caught and fixed a real bug along the way (`clock.py`'s hardcoded `STARTING_CLOCK`) and a display-formatting inconsistency (`statistics.mean()` silently returning `int`).

## Open flags (pending input)
- Naming/branding for the repo and landing page -> defer to the build session, float a few options then.
- Genericizing the self-review skill/command (`.claude/commands/chess-review.md` currently reads as Omri-specific) hasn't been scoped in detail.
- The setup questionnaire itself (what it actually asks, how toggles work, what else besides time-management it covers) still needs designing -- the 7 patterns it will offer are now all built, but the questionnaire flow around them isn't.
- No build session scheduled yet -- this was discovery only, per the grill-me format.
