# Chess Learning System: Build Plan

**Created:** 2026-10-19
**Goal it serves:** 1600 rapid (10+0) on chess.com. Currently 1193.
**Discovery session:** `brainstorms/2026-10-19_chess-learning-routine.md` (full reasoning behind every choice here)

---

## What this is

A set of tools that turn Omri's own games into targeted training, replacing a paid chess.com membership with local Stockfish plus custom software. Secondary goal, stated explicitly: the build itself should grow his Claude Code skills and produce something presentable.

**The diagnosis it is built around.** Two failure modes, one root cause:

1. **One-move collapses** from winning positions. Visible in six batches of existing engine data.
2. **Slow failure to capitalize** on a lead over many moves, with no single identifiable blunder.

Underneath both, in Omri's words: *"thinking about my opponent's possible move under the time pressure."* A process gap, not a knowledge gap. Tactics 1871 against Rapid 1193 is not evidence that he needs more pattern recognition; it is evidence that puzzles announce a win exists and real games do not.

"Improve my endgames" is not a third item. It is the same problem as failure mode 2.

---

## Four rules every training surface must obey

These exist because Omri raised the risk himself: training with hints and explanations could degrade the unaided board-reading he needs mid-game. They are constraints, not preferences.

1. **Commit before explain.** Position shown cold, move committed, explanation only after. Feedback after a commitment teaches; commentary before it is a crutch.
2. **Never state that a win exists.** Do not reveal whether a position is winning, equal, or lost.
3. **Include null positions** where the correct answer is a quiet consolidating move, or just not losing. This is the single highest-leverage design choice in the build, because it is the thing that attacks the tactics-to-rapid transfer gap directly.
4. **Clock the drills,** calibrated to his real measured per-move time. Training should be harder than the game, not easier.

Applied to game review as well: **he writes his own guess at what went wrong before seeing any engine output.** The recorded gap between his guess and the engine's answer is his board-reading skill, measured over time.

---

## The session routine

4 sessions per week, about 12 rapid games per week. That volume is the fuel supply for everything below; the diagnostic needs roughly three weeks of it to find real patterns.

| Block | Time | What |
|---|---|---|
| Play | ~40 min | 2-3 rapid games, 10+0, chess.com |
| Self-review | 5 min | His guess at what went wrong, before any engine output |
| Engine pass | automatic | Pipeline runs on the games just played |
| Drill | 15 min | Positions from previous sessions, cold and clocked |
| Book | 20 min | Rozman *How to Win at Chess: Intermediate*, one concept, logged in his own words |

---

## Milestones

Sequenced so the cheapest thing that could invalidate later work runs first.

### M0: Foundation and clock analyzer -- DONE 2026-10-21

**Why first:** it is cheap, it shares all its plumbing with everything downstream, and it can redirect a whole workstream before that workstream is built.

- `scripts/chess/fetch.py` -- pull games from the chess.com public API, filter to rapid 10+0, store raw PGNs. Public endpoint, no auth, no membership. Idempotent, re-runnable. Pulled the full archive: 1,506 rapid 10+0 games, 2020-2026.
- `scripts/chess/store.py` -- local SQLite store (`scripts/chess/chess.db`, gitignored): games, moves, evaluations, annotations, drill history. Everything else reads and writes through this. Evaluations/annotations/drills tables created now (empty) for M1/M2/M3.
- `scripts/chess/clock.py` -- parses the `[%clk ]` annotations already present in chess.com PGNs, derives per-move time spent, buckets by game phase (opening/middlegame/endgame, with a short-game fallback to even thirds).

**The hypothesis M0 exists to test:** if Omri burns most of his clock in the opening and early middlegame and reaches won endgames with a minute left, then failure mode 2 is a **time-allocation problem, not an endgame-knowledge problem**, and the fix is pacing rather than technique study.

**Verdict: hypothesis does NOT hold.** Full report at `clock-analysis-report.md`. Entering the endgame phase he averages ~381s (6.4 min) remaining in games he eventually wins, ~327s even in games he loses -- only 4-5% of games see him under 60s by that point. True across the full 2020-2026 archive and when restricted to 2026 alone (ruling out old habits diluting a real recent pattern). **M4 proceeds as originally scoped, not reshaped** -- failure mode 2 looks like a genuine conversion/technique gap, not a clock-management one. Caveat flagged in the report: this doesn't yet confirm these are genuinely winning positions at endgame entry, since that needs M1's real evaluations -- worth a finer-grained re-check (clock at the exact moment an advantage starts eroding) once M1 exists.

**Upgraded 2026-11-29** (Phase 1 of the "make the whole pipeline shareable" project, `brainstorms/2026-11-29_chess-routine-shareable.md`): the self-review flow only ever flagged one game's single longest/fastest move. `scripts/chess/clock_patterns.py` adds four pattern types across the whole archive and within a single game, all calibrated to the player's own time quartiles rather than fixed seconds (required once this ships publicly -- a 10+0 player's "fast" and a 3+0 player's "fast" are different seconds):

- **Speed-vs-mistake, bucketed and phase-isolated.** Across the full archive: fastest quartile 3.7% blunder rate, slowest quartile 14.7% -- a clean, monotonic relationship, and the **opposite** direction of what "blunders come from fast moves" would predict. Sharpest in the endgame specifically: fastest quartile 4.7% blunder rate vs. slowest quartile 24.3%. Reads as a confound rather than causation -- harder positions take longer to think about *and* are more likely to be gotten wrong, so slow moves are disproportionately the hard, risky ones, not slowness itself causing the error.
- **Tilt** (faster and worse in the 3 moves after a cliff) **vs. recovery** (slower and held): 12.7% tilt, 42.2% recovery, 45.1% flat across 268 cliffs checked. Recovery is more common than tilt.
- **Phase clustering** of fastest moves: 91.7% of games show real clustering in at least one phase, overwhelmingly the opening (52 of 72 games) rather than the endgame (24) -- consistent with book/known theory being played fast.
- **Chronological drift:** middlegame time per game has dropped across the archive's thirds (207.5s -> 191.4s -> 151.9s) while endgame time has risen slightly (72.0s -> 76.7s -> 83.2s); clock remaining at move 40 has grown accordingly (208.5s -> 265.5s -> 260.0s) -- consistent with faster, more confident middlegame play over time freeing up clock for the endgame.

Wired into `review_session.py` (per-game `tilt`/`phase_clustering`, surfaced by `/chess-review`) and a standalone `clock_patterns.py --write` -> `projects/chess/clock-patterns-report.md` for the archive-wide view, same pattern as `detect.py --write`. Verified against the real archive and spot-checked against game 1515's known cliffs (2026-11-28 study-log entry) before trusting it.

**Phase 2 of the shareable-pipeline project, done 2026-12-04: genericized the pipeline so it's not hardcoded to Omri's account.** New `scripts/chess/config.py` is now the single place a username, time class/control, or local Stockfish path live -- read from `scripts/chess/config.json` (gitignored, personal; `config.example.json` is the committed template) with env-var overrides for quick testing. `find_stockfish()` checks the configured path, then `PATH`, then a short list of common per-OS install locations, before exiting with a pointer to the manual rather than a bare traceback. Every module that had `USERNAME = "shamgi"` or a hardcoded `"rapid"/"600"` default (`fetch.py`, `clock.py`, `clock_patterns.py`, `detect.py`, `drills.py`, `patterns.py`, `convert.py`, `store.py`) now reads it from `config`; `engine.py`'s Stockfish path resolves lazily inside `Engine.__init__` rather than at import time, so modules that only need a helper function from `engine.py` (like `detect.py`'s `pov`) don't force a Stockfish lookup they don't need. Verified by importing all nine touched modules clean and re-running `detect.py` against the real 679-game archive -- same output as before the refactor. Omri's own `config.json` (gitignored) carries his real values so nothing changed for his own use.

**Not yet done, left for the manual/repo-extraction pass:** `.claude/commands/chess-review.md` and a few docstrings (`build_board.py`, `sync_puzzles.py`) still read as Omri-specific in prose ("Omri's call", "his own level") -- harmless to a stranger's pipeline actually running, just not generic-sounding yet. Also unaddressed: `detect.py`'s `--since` default year (2026) won't self-update, and the Lichess puzzle pool in `drills.py`/`sync_puzzles.py` is centered on Omri's own rating band -- both fine as defaults, worth flagging in the manual as things a new user should check/override.

**Phase 2 continued, 2026-12-04: 3 new time patterns, decided for the shareable pipeline's planned setup questionnaire** (full discussion: `brainstorms/2026-11-29_chess-routine-shareable.md` Q11). Reviewing Phase 1's four patterns surfaced two real gaps, plus Omri wanted increment-usage covered since a shared version needs to work for players who don't play 10+0 like he does. Explicitly decided alongside this: the shipped pipeline will NOT support open-ended, player-defined custom patterns -- the questionnaire ships with a fixed, designed menu (now 7 patterns total), and anyone wanting something genuinely custom runs their own Claude Code against their own copy.

- **Time-pressure effect** (`bucket_clock_remaining_vs_mistake`) -- buckets moves by how much clock was LEFT overall (quartiles of `clock_seconds`, archive-wide), not how long the current move took. A real, distinct effect: 15.0% blunder rate / 177cp mean loss in the quartile with the least clock remaining, vs. 1.7% / 24cp in the quartile with the most.
- **Clock parity vs. opponent** (`clock_parity_vs_mistake`) -- chess.com's PGN logs both players' clocks, so for each move this compares the player's own clock (as of their last move) to the opponent's (as of the opponent's last move) at that same instant. Bucketed ahead/even/behind using a dead zone sized as 5% of the configured base time (not a fixed number of seconds, so it still means the same thing on any time control). Real, slightly counter-intuitive finding: being roughly even is the safest bucket (7.7% blunder rate) -- both being ahead (12.5%) and behind (12.0%) correlate with worse play.
- **Increment usage** (`increment_usage`) -- compares average time spent per move to the increment itself; reports whether the player nets banking it or burning through it, overall and by phase, plus whether burned moves blunder more than banked ones. Returns a clean "not applicable" when the configured time control has no increment (Omri's own case, since he plays 10+0).

**Real bug caught and fixed while designing clock parity:** `clock.py` hardcoded `STARTING_CLOCK = 600.0` regardless of the configured time control. Harmless for Omri's own games, but would have silently miscalculated the very first time-spent reading for each color on any other time control -- now reads `config.BASE_SECONDS`. Also fixed a cosmetic formatting bug the verification pass surfaced: `statistics.mean()` returns a plain Python `int` when an integer average lands exactly on a whole number, so one output bucket printed "73" while its siblings printed "134.8" -- forced `float()` before rounding everywhere a mean gets reported, across both the new patterns and the three Phase-1 ones that had the same latent issue.

All three wired into `build_report()` and the standalone `clock_patterns.py --write` report, verified against the real archive.

**Phase 3, 2026-12-04: the manual, rebuilt as an interactive setup wizard after Omri's review of the first draft.** The first pass (a plain markdown file, built by a background agent) was accurate but came back with four pieces of feedback: too dry/not tutor-like, too little explanation of basic technical steps (what a terminal even is), install links should be one direct link per OS with no package-manager branches, and -- the real structural problem -- too complicated, specifically no git cloning or hand-editing JSON for a non-technical player.

Fixed at the root rather than documented around:
- `config.py` gained `ENGINE_DIR` (`scripts/chess/engine/`, committed with a README, gitignored for the actual binary) as the first thing `find_stockfish()` checks after `config.json` -- so "download Stockfish, drop the file in this folder" is a complete, zero-configuration instruction on every OS.
- `setup_wizard.py` -- an interactive, beginner-friendly Q&A (username, time class, time control) that writes `config.json` itself, installs the two pip dependencies, checks Stockfish is findable, and offers to run the first real analysis immediately.
- `run_session.py` -- the reusable "pull games, analyze, rebuild drills" sequence, used by both the wizard's first run and every session after.
- Double-click launchers per OS: `setup.bat`/`setup.command`/`setup.sh`, `update.bat`/`update.command`/`update.sh`.
- `projects/chess/setup-wizard.html` replaces the plain-markdown manual entirely -- an actual multi-step wizard (stepper, Next/Back, OS tabs that remember the player's choice across every step), in the project's existing parchment/walnut/gold identity.

Verified `_find_in_engine_dir()` ignores its own README and correctly picks up a dropped-in file; verified `setup_wizard.py` end-to-end in an isolated copy with simulated answers, without touching Omri's real `config.json`. Full reasoning in `decisions/log.md`.

**Phase 4, 2026-12-04: the public landing page (`projects/chess/landing-page.html`), done and approved.** Hero, the core insight, a stage-by-stage walkthrough, the four hard rules, privacy, closing CTA. Headline locked to "Train on the games you actually played" over sharper tactics-vs-uncertainty alternatives, on Omri's reasoning that the project's real core is a personalized coach built from your own game history. Two verified grandmaster quotes placed where they actually argue the point (Capablanca on learning from losses; John Nunn on the clock being part of the game). Conversion drills were cut from the marketing copy as redundant-feeling next to the drills section, though `convert.py` remains a genuinely distinct feature in the product itself.

Two design passes followed. The first fixed three real dark-mode contrast bugs: `--accent-ink` (a near-black intended as text *on* the gold fill) was also serving as accent-colored text *on* the dark page ground in eyebrows, rule numbers, stage icons and every link, rendering them near-invisible. Split into `--on-accent` and `--accent-text`, both checked for contrast. The second, after Omri asked for a bigger visual step, fixed a broken rules grid (`auto-fit` resolved to 3 columns and stranded card 04 alone; now a locked 2x2) and added a four-layer chess visual system: a fixed full-page checkerboard texture, a hero board showing a real position whose nine pieces fade in sequentially before three gold markers flag squares a beat later, oversized piece glyphs cropped by section edges on slow drift cycles, and ascending-value piece watermarks in the rule cards. All three decorative opacity levels are tokens raised in dark mode, since identical opacity reads fainter on a dark ground.

Open, both expected: "View the code" has no target until the public repo exists, and the page title is descriptive rather than a product name (naming still deferred).

### M1: Engine layer and the two detectors -- CODE DONE 2026-10-21, BATCH ANALYSIS RUNNING

- `scripts/chess/engine.py` -- Stockfish wrapper (`C:\Users\User\OneDrive\Documents\stockfish\stockfish-windows-x86-64-avx2.exe`), full-game analysis at depth 18, evaluations cached in the store (`scripts/chess/chess.db`) so no position is ever analyzed twice. One eval per ply, White-POV centipawns; cp_loss and is_best_move computed against the engine's top choice from the position before each move.
- `scripts/chess/analyze_batch.py` -- resumable driver, newest-first, checkpoints to the DB after every single game so it's safe to interrupt and resume anytime. **Rescoped 2026-10-21, same day:** first launched against the full 670-game 2026 set assuming ~0.9s/position (one fast opening-only benchmark), but real per-game pace varied 4x on the first two games (63s vs 400s) -- true cost looked more like 20-30+ hours of continuous 3-thread CPU, not the estimated 12. Stopped and relaunched with `--limit 60` (the most recent 60 games) instead: the original six-batch diagnosis that found both failure modes was built from about that many games total, so a fresh ~60-game sample is enough to validate the decay detector and produce a real report, without tying up the machine for a day plus for marginal gain. Full-archive backfill (`--since 2020-01-01`, no `--limit`) stays available as optional, opportunistic future work -- mainly useful for M5's pattern matcher later, not blocking anything now.
- `scripts/chess/detect.py` -- two detectors, runnable against whatever's analyzed so far (prints coverage N/670):
  - **Cliff detector.** Single-move cp_loss >= 200 on my own moves. The known-good one; existing tracker output is full of its findings.
  - **Decay detector.** My-perspective eval peaking >= 150cp then eroding to <= 0cp over >= 10 plies with no single qualifying cliff inside. This does not exist anywhere else and is the only thing that can see failure mode 2.
  - `is_hollow_streak()` -- carried forward from the retired bi-weekly routine: long engine-best streaks are frequently hollow (book moves, king shuffles in decided positions) and must not be scored as skill. Reusable filter for whenever M3/M6 build highlight selection.
  - Clock join built in: every cliff and every decay-window move carries its `time_spent`, directly answering "do blunders come from fast moves?" (report section: "Direct answer").

**Deliverable:** `python scripts/chess/detect.py --write` → `projects/chess/engine-analysis-report.md`, a recurring-pattern report (not "best game of the batch") that refreshes as coverage grows. Re-run once the background batch has made real progress -- with 1 game in, the pipeline is confirmed working end to end but has nothing statistically meaningful to say yet.

### M2: `/chess-review` slash command -- DONE 2026-10-21

The daily driver. One command at the end of a session.

- `scripts/chess/review_session.py` -- finds games played since the last review (new `games.reviewed_at` column; all 1,506 pre-existing games bulk-marked reviewed on rollout so this starts clean, not with a backlog), ensures each has clock + engine data (running inline if the M1 batch hasn't reached it yet), runs the cliff/decay detectors, and prints structured findings as JSON -- no prose, that's Claude's job.
- `.claude/commands/chess-review.md` -- the command itself. Asks for his self-review guess BEFORE showing any engine output (rule 1), **Claude writes the natural-language explanations** (Stockfish supplies the number, the model supplies the reason the move loses -- the division of labour that makes the system work and the thing Omri actually asked for), states the guess-vs-engine gap plainly, appends a dated entry to the new `study-log.md`, then marks the games reviewed.
- **Bug caught building this, fixed before it could compound:** a cliff's cp_loss showed 99986 -- a mate-score arithmetic artifact (eval_white_prev to eval_white_after differenced straight through a mate-score conversion), the exact failure class the retired routine's "hollow streak" lesson warned about, just manifesting differently. Fixed at the source in `engine.py` (cap eval magnitudes to +/-1000 before diffing, going forward) and at read-time in `detect.py` (clip anything already stored above 2000, for the games M1's batch had already analyzed before the fix landed).

### M3: Drill generator and HTML board -- DONE 2026-10-21, local build verified

The showable piece. Portfolio value is an explicit requirement, so it got a real design pass and a real browser test (Playwright, installed for this), not just a static-file check.

- `scripts/chess/sync_puzzles.py` -- downloads Lichess's CC0 puzzle DB (one-time, ~307MB compressed), reservoir-samples down to a 3,000-puzzle working pool in Omri's rating band (993-1393, centered on his rapid rating -- the puzzles aren't meant to test raw tactical difficulty, since Tactics 1871 already shows that's not the bottleneck). **Hit a real SSL issue downloading:** Python's bundled CA store had a stale Let's Encrypt intermediate in this environment (confirmed via `openssl` that the leaf cert itself was valid), while curl/schannel validated fine against Windows's live-updated trust store -- fixed by shelling out to curl for this one download rather than disabling verification.
- `scripts/chess/drills.py` -- builds a drill set as JSON from three sources, shuffled together: his own blunder positions (one move *before* the mistake, from M1's cliffs), his own null positions (quiet moments where cp_loss was low and the position wasn't already decided), and the Lichess puzzle pool. **The mixing is the mechanism, not a convenience** -- every puzzle is by construction solvable, which would violate rule 2 on its own; interleaving with his own null positions means he can never assume a win exists. **The flagged v1 limitation (single-answer only) got fixed the same day it was hit in practice.** Omri played Bxb4 on a null drill whose own explanation said "Nxb4, Bxb4, and Rb8 all land within 20 points of each other" -- and got told "Not quite" anyway, directly undercutting what null positions are supposed to teach. Fixed with `_acceptable_moves_uci()`: a MultiPV query at build time (depth 16) accepts any move within 30cp of the best for own_blunder/own_null drills, computed once per selected drill after the 20 are picked (not per candidate, to keep engine calls bounded). Lichess puzzles stay single-answer on purpose. Feedback now distinguishes the primary answer, an accepted alternate ("that works too"), and wrong.

**Second explanation-persistence bug hit in the same session, same root cause as the MIN_PLY fix earlier:** regenerating to add this tolerance feature silently reset all 20 hand-written explanations to null again. Fixed properly this time: `drills.py --write` now carries explanations over from the existing file by `(fen, correct_move_uci)` key before overwriting, verified by running the generator twice in a row ("20 carried over, 0 still need one").
- `scripts/chess/build_board.py` -- bakes the drill set into one self-contained HTML file (`projects/chess/drill-board.html`): no live engine, no external libraries or CDN, works offline. Chess pieces rendered via Unicode glyphs on a hand-built 8x8 grid (no chessboard.js dependency). Enforces commit-before-explain structurally (no engine data reaches the page until a move is clicked or skipped) and a clock calibrated to his real measured per-move time from M0 (8s -- tighter than his 8-14s/move average, per rule 4: harder than the game, not easier). Theme-aware (light/dark), orients the board to whoever's actually on move.
- **Real bug caught in browser testing, not just a lint pass:** the board didn't visually update after a move was committed -- feedback said "Right -- b6b7" but the piece stayed on b6. Fixed with a minimal move-applier (`applyMove`) handling captures, promotion, castling, and en passant, so the resulting position actually reflects what should have happened. Verified via Playwright: real click-driven moves, skip path, and the full-session summary screen, in both light and dark color schemes.
- **Three more fixes from Omri's first actual use, not caught by Playwright:** white/black pieces were hard to tell apart (font-default unicode glyph rendering, not a correctness bug but a real legibility one) -- fixed with explicit per-color CSS (white: light fill + dark stroke, black: solid dark); no indicator of whose move it was, which combined with the piece-color issue led to misreading a Black-to-move position as his own -- fixed with a dot + "White/Black to move" label; skip/next buttons required scrolling -- moved to a side column next to the board (falls back below the board on narrow viewports).
- **Caught a real content bug from Omri's use: a drill was the literal starting position of a game, flagged as "this cannot happen."** It technically passed the own_null filter (cp_loss=0, eval=0 -- textbook "quiet and not losing"), but a null drill is supposed to be a mid-game decision point with several reasonable options, not move 1 of some game, which every White game ever played looks identical to and represents no real choice. Fixed with a `MIN_PLY` floor (10 plies, same concept as detect.py's existing book-move cutoff) excluding early plies from both own_blunder and own_null candidate pools. **Regenerating to apply the fix revealed a second, more structural problem:** every one of the 20 drills changed, not just the degenerate one, because all three sources shared one global random state -- changing how many `random.shuffle()` calls one source consumed silently reshuffled the others too, orphaning every hand-written explanation at once. Fixed by giving each source its own independent `random.Random(seed)` instance, so a future filter tweak in one source can't ripple into the others. (Separately, the actual regeneration also picked up 16 more analyzed games from M1's batch finishing mid-session, which would have changed the picks anyway -- but the independent-RNG fix is what prevents *unnecessary* full reshuffles going forward.) Rewrote all 20 explanations against the refreshed set, verifying the trickier tactical claims directly with the engine again (e.g. traced exactly why a rook check was needed before a bishop could capture a queen that looked immediately loose -- a blocked diagonal, not a free shot).
- **Clock mechanism went through two real iterations, both from Omri actually using it.** First flag: the single 8s countdown felt rushed, and his diagnosis was sharper than "give more time" -- it was calibrated to real per-move time *during a game*, where he's never starting cold, versus a drill which shows a never-seen-before position every time. First fix was a two-phase design (unclocked "study," then a "Ready -- start clock" button for the timed decision). Omri didn't like the Ready button and proposed a better mechanism himself: a stopwatch that counts up from the moment the drill loads, with the 8s shown as a target rather than enforced -- going over it is reported in the feedback, never cuts the drill off mid-thought. This is strictly better: no artificial gate, and the recognition-time problem gets absorbed for free, since the full elapsed time (reading included) is just what gets measured. Verified it never auto-skips even well past target (waited 10.5s with no action, confirmed the drill stayed open and interactive) before shipping. Summary screen now also reports a "within target" rate across the session.
- **Explanations, added after Omri asked where the "why" was.** The board had no explanation anywhere -- reasonable question, since nothing in M3 had actually built one. Resolved: per-drill, immediately after reveal (not batched to the end of a session, which would mean reading about a position you can no longer picture), baked into the drill JSON at build time since the board has no live model access by design. For the 15 own_blunder/own_null positions, grounded in real local Stockfish MultiPV output plus (for blunders) what was actually played, looked up from the store -- verified the trickier tactical points directly with the engine before writing claims about them (e.g. confirmed `id=6`'s Bd5 just hangs to a simple Nxd5, not a fork, before describing it that way). Lichess puzzle explanations grounded the same way. **Also fixed the default drill count (was 60, now 20):** the 15-minute drill block in the session routine was never actually checked against 60 drills x 8s plus reading time -- it didn't fit. Sampling is now seeded (`--seed`, default fixed) so hand-written explanations survive a rebuild rather than going stale against a freshly-randomized set every run.

### M4: Conversion drills (terminal) -- DONE 2026-11-02

**Gate cleared by M0.** The clock analysis found plenty of clock remaining on reaching the endgame, so the failure is technique, not pacing, and replaying the positions is the right intervention.

`scripts/chess/convert.py`. Replays his own blown winning positions against a live local Stockfish, from his own side, repeatedly. Terminal rather than browser because it needs an engine on every move.

- **Sources:** cliff-from-winning positions (the position just before a single-move collapse, +300 or better), decay-episode peaks, and level **control positions**.
- **Control positions are how rule 2 survives here.** "Convert this" announces that a win exists, by construction. Rather than weaken the rule, level positions from his own games are dealt into the same session and the evaluation is never shown while he plays, so he cannot assume a win is present just because a drill came up. A session of nothing but genuine +300 positions would train the exact "a win is here, go find it" reflex the four rules exist to prevent.
- **Opponent at 1400 Elo by default,** above his real opponents, not full strength. Rule 4 wants training harder than the game, but a full-strength Stockfish makes many genuinely won positions unwinnable in practice and teaches nothing.
- Stopwatch with a soft target, never a cutoff, per the 2026-10-21 decision.
- Results land in a new `conversion_attempts` table, which is what feeds the "conversion rate from +300 or better" row in Measurement. Verdicts: converted / held / slipped / lost / skipped, with a zero-move skip deliberately excluded from the rate so declining a position never counts as losing it.

**Finding that revises the original diagnosis.** Across the 63 analyzed games, the decay detector finds only **4 clean decay episodes**, while 344 peak-to-trough windows were rejected *because a cliff occurred inside them*, and there are 262 cliffs in total. So when he loses a lead, there is almost always a single identifiable blunder inside the collapse: roughly 96% of lead-losing windows contain one, and pure slow dissolution with no blunder anywhere is about 1%.

This substantially reframes failure mode 2 from the 2026-10-19 diagnosis. "Slow failure to capitalize on a lead over many moves" is real in the sense that leads do erode over many moves, 359 times across 63 games, but the mechanism is **repeated discrete blunders**, not gradual technical drift. M4 still earns its place, and arguably more than before: M3 shows one position and asks for one move, whereas M4 requires staying clean across a whole conversion against resistance, and the data says the blunder usually arrives several moves after the peak. But the plan should stop describing M4 as a remedy for technical dissolution, and the "improve my endgames is the same problem" reframe is weaker than it looked.

### M5: Book loop and position-pattern matcher -- DONE 2026-11-02

- **Concept log** at `projects/chess/concept-log.md`, one entry per studied chapter in his own words, appended via `patterns.py --log "..." --pattern <name>`. Read the book in order, since Rozman built a sequenced curriculum and skipping around breaks dependencies.
- **`scripts/chess/patterns.py`** back-searches the whole archive for positions matching a concept's structural conditions, then shows what he actually did. Five patterns: `opposite_castling`, `open_file_unclaimed`, `their_isolated_pawn`, `my_passed_pawn`, `their_king_uncastled`.
- Every pattern answers two questions, and the second is the one that matters: did the condition hold, and what did he do about it over the next 12 plies. A matcher that only answered the first would report "this came up 40 times" and teach nothing.
- **Blunder overlay,** added because of M4's finding: each match also reports whether a real cliff landed inside the window where the concept was live. "The concept applied and you blundered right there" is sharper than either fact on its own.
- Reports lead with the games he got **wrong**, since that is where the reading pays off.

**First run across the archive:**

| Pattern | Games | Played it | Missed | Blundered in-window |
|---|---|---|---|---|
| opposite_castling | 15 | 2 | 13 | 12 |
| open_file_unclaimed | 51 | 20 | 31 | 25 |
| their_isolated_pawn | 50 | 23 | 27 | 20 |
| my_passed_pawn | 36 | 10 | 26 | 19 |
| their_king_uncastled | 34 | 25 | 9 | 16 |

`opposite_castling` is the standout: 13 of 15 times he did not start the pawn storm, and 12 of those 15 games carried a real blunder inside the same window. Treat these as a first read rather than a verdict, since each pattern is a crude structural proxy for a concept rather than the concept itself.

### M6: Routine consolidation -- DONE 2026-10-21

- **Mirrored both routine prompts into the repo first** (`routine-prompts.md`), via direct `RemoteTrigger` API access rather than the claude.ai UI -- unblocked in one step rather than needing a separate manual-transcription session.
- **Fixed Routine A (`trig_01BaX2JcLCMbWYVAHh792kSd`):** now always appends a Rating Log row every 3-day run (not only when ratings change), with a **games-played-per-format column**. Backfilled retroactively against the real chess.com archive for Jul-Oct 2026, which confirmed the hypothesis exactly: **zero rapid games played in every single window from Sept 4 through Oct 19** -- 8 straight rows, ~6.5 weeks, that "Rapid unchanged" never made visible on its own.
- **Retired the metadata flagger** (was Part 3 of Routine A). ~100 flagged rows, almost all "decisive finish (checkmate)", because at 1200 nearly every game ends in mate -- it flagged nearly everything so it discriminated nearly nothing.
- **Retired Routine B (`trig_01JFSQUYQf78TzhRxQmxuHoQ`)**, disabled not deleted. Its input (the flagger) is gone, and it's superseded by M1's local pipeline once built. The one lesson worth carrying forward -- long engine-best streaks are frequently hollow and must not be scored as skill -- is preserved in `routine-prompts.md` and the tracker's retired tables.
- Improvers Club candidate selection becomes a query against the local store once M1/M2 exist, rather than its own scheduled routine -- still pending on M1/M2, not yet built.

---

## Measurement

The rating is a lagging indicator. 1193 to 1600 is realistically a 6 to 12 month climb, so judging the system on rating in December would wrongly declare it broken.

**What should move by December:**

| Metric | Source | Direction |
|---|---|---|
| Blunders per rapid game | M1 cliff detector | down |
| Advantage-decay episodes per game | M1 decay detector | down |
| Conversion rate from +300 or better | M1 + store | up |
| Gap between his self-review guess and the engine | M2 | down |
| Repeat-blunder rate on drilled positions | M3 drill history | down |
| Clock remaining on reaching a winning endgame | M0 | up |
| Rapid games played per week | fixed Routine A | at or above 12 |

Rating follows those. If they improve and rating does not, something is wrong with the model of the problem, and that is worth knowing.

---

## Out of scope for v1

- **Openings.** Caro-Kann as Black, London and d4 setups as White. Left out deliberately: most points between 1200 and 1600 are lost in the middlegame. An acknowledged gap, not a resolved question.
- **Human coach in the loop.** The occasional NM Dane Mattson online lessons stay as they are; the system does not prepare material for them.
- **Blitz.** Not the goal format. Blitz games get stored but not analyzed or drilled.

### Shareable pipeline, Phase 5: the stranger test (2026-12-06)

Ran the pipeline the way a stranger would, rather than reading it: a clean `git archive` copy
outside the repo, a downloaded Stockfish dropped into `engine/`, and the setup wizard pointed at
a genuinely different chess.com account (`ure95`). Confirmed the shipped copy carries no personal
data at all, and that the full chain works for someone who is not Omri: 136 games fetched, 8,129
moves clock-parsed, 3 games analyzed at depth 18, reports written, 11 drills built and explained,
playable board produced.

It found five real bugs, every one of them invisible from reading the code:

**1. The clock-analysis stage was silently dead for every new user.** `run_session.py` never
called `clock.py`, the only thing that populates the `moves` table with per-move clock readings,
time spent and phase. Symptom on the clean copy: 136 games, 132 engine evaluations, and zero rows
in `moves`. That starves all seven clock patterns, `detect.py`'s fast-moves join, and the drill
clock calibration. Omri's own setup never showed it because he had run `clock.py` by hand during
M0, and `review_session.py` parses clock inline for reviewed games only. Fixed by inserting the
step before the engine pass; verified it then populates 8,129 moves, and that re-running it after
analysis is non-destructive (evaluations survive, since `clock_parsed` gates re-parsing).

A worthwhile side finding: the counter-intuitive speed-vs-mistake result reproduced on an
unrelated player's archive (slowest time quartile 18.8% blunder rate vs 5.9% for the fastest),
which is real evidence the pattern is not an artifact of Omri's own games.

**2. Output paths were hardcoded to this repo's layout.** Five modules wrote to
`parent.parent.parent / "projects" / "chess"`, which does not exist in a standalone download.
Replaced with `config.OUTPUT_DIR`, resolved in order: `output_dir` in config.json, then this
repo's `projects/chess/` when it actually exists, then an `output/` folder next to the scripts,
created on demand by `config.output_path()`. Nothing changed for Omri's own runs.

**3. The puzzle pool was pinned to Omri's rating band** (993-1393, his rapid rating plus or minus
200). An 1800-rated player would have been drilling puzzles 400+ points too easy. `sync_puzzles.py`
now centers the band on the player's own rating, taken from the most recent fetched game in their
local database, falling back to chess.com's public stats API and then to a neutral default that
names itself as a guess.

**4. Nothing ever ran the puzzle sync**, so a first run printed a WARNING about a missing file
that reads like a crash. The wizard now offers the one-time download once, with the 300MB size
stated plainly and fully skippable, and `drills.py`'s message explains that an own-games-only set
is a legitimate outcome.

**5. Network failures and typos produced raw tracebacks.** Hit a real transient 403 from
chess.com's rate limiter mid-test. `fetch.py` now retries 403/429/5xx with exponential backoff,
exits on 404 with a plain-language pointer at the username setting, and reports an unreachable
network separately.

### Drill explanations, automated for anyone (2026-12-06)

Omri questioned whether explanations were generated from Stockfish analysis. They were grounded in
it, but no code ever produced them: all 20 of his were written by hand, in-session, each time the
drill set changed, and `drills.py` only ever carried them over across rebuilds. Its own docstring
pointed at an `explain_drills.py` that had never existed.

Now built, as two deliberately separate halves so the project's stated division of labour survives
contact with a stranger's machine:

- **`explain_drills.py`** gathers evidence and writes no prose. `--out` runs a depth-18, MultiPV-4
  scan on every drill lacking an explanation and emits, per drill: the position and side to move,
  the stored answer plus the within-30cp moves the board also accepts, the engine's top four lines
  with evals from the mover's point of view and SAN continuations, and the real-game context (the
  move actually played, seconds spent on it, measured cp_loss, eval before and after, game URL and
  result). `--apply` patches written text back in, keyed on (fen, correct move) rather than drill
  id, since id is only array position and shifts on every reshuffle.
- **`.claude/commands/chess-explain.md`** is the prose half, run by the player's own Claude Code.
  It encodes the five rules that each exist because breaking one caused a real problem: never
  phrase the real-game move as live feedback (the board is baked offline and cannot know what was
  just clicked); never claim a refutation that is absent from the engine's own lines; do not
  manufacture drama on `own_null` positions, where the right answer is just not losing; use the
  measured number rather than an estimate; and follow the repo's writing rules.

`run_session.py` now prints the real board path and, when any drill is bare, points at
`/chess-explain`, framed as a pointer rather than an error since the board still scores answers
and shows the engine's move without explanations.

Verified end to end on the stranger's archive: evidence gathered for 11 drills, all 11 written
from that evidence alone, applied, board rebuilt, three distinct strings grep-confirmed in the
HTML. Edge paths checked too: explanations survive a `drills.py --write` rebuild (11 carried over,
0 missing), the all-explained case no-ops cleanly, and a stale key reports itself as unmatched
rather than failing silently.

### M1 extended: three new detectors, and one dropped (2026-12-06)

`detect.py` had only ever looked at the player's own moves. The opponent's `cp_loss` has been
stored since M1 and was never read once, which is half the information in the table.

**Unpunished gifts.** Opponent mistakes of 200cp or more that genuinely handed something over,
and whether the advantage survived the next two of the player's own moves. Skips gifts arriving
in an already-decided position, since being handed more when you are six pawns up is not a
conversion test. First run: 171 gifts across 74 games, 70% held, **30% given straight back**. A
detail worth keeping: mean time spent on the reply is 13.2s when the advantage is lost against
10.2s when it is kept, so this is not simple haste.

**Cliff origin split.** Of all cliffs, how many squandered a position that was already winning
(94, 33%), came from roughly level (117, 41%), or made an already-lost position worse (73, 26%).

**Blunder rate by opponent accuracy.** Every one of the player's moves, bucketed by how accurate
the opponent's immediately preceding move was. This is the direct test of the root cause stated
on 2026-10-19, "thinking about my opponent's possible move under the time pressure", which
predicts mistakes clustering when the opponent plays *well*.

| Their previous move | His moves | His blunders | His blunder rate | Mean cp_loss |
|---|---:|---:|---:|---:|
| accurate (<= 20cp) | 1,379 | 110 | 8.0% | 83.9 |
| loose (21-199cp) | 790 | 85 | 10.8% | 90.1 |
| a real mistake (>= 200cp) | 283 | 89 | **31.4%** | 318.2 |

Monotonic, large samples, a 3.9x spread, and **the opposite of the hypothesis**. The most
dangerous moment is the move right after the opponent slips, not when they are pressing. This
corroborates the gifts finding from the other direction and yields one concrete habit: when the
opponent errs, slow down rather than speed up. The 2026-10-19 root-cause framing should be
treated as superseded by this, not merely unconfirmed.

**Blunder rate by move type**, from a board replay (tags overlap deliberately; "quiet" is the
complement): check 13.6% (n=213), quiet 12.2% (n=1,704), capture 8.8% (n=593), recapture 3.4%
(n=232), promotion 0% (n=10). So forcing-line miscalculation is not the problem. Quiet-position
drift is, and checks are the single worst category, which reads as over-eager forcing play.

#### Dropped: a "missed wins" detector, and why it cannot exist

Proposed as "the engine's best move was winning but the move played kept the game level",
pitched as structurally invisible to the cliff detector. It returned zero results across 74
games, and the reason is a real property of engine evaluations worth recording permanently:

**The evaluation before a move already assumes the mover then plays the best move available.**
Measured across 2,419 real moves, `(eval reached + cp_loss) - (eval before)` has a median of
exactly 0.0cp. So a win being available while the position reads as level is impossible by
construction, and the filter contradicted itself.

The salvageable reading, "a winning position that stopped being winning", was tested too: 50
instances, of which **100% were already reported as cliffs**. Shipping it would have duplicated
an existing section. Replaced with the cliff origin split above, which asks the useful question
underneath off the same data.

The first version of the reaction detector failed identically. It defined a strong opponent move
as engine-best AND shifting the eval by 75cp, but an engine-best opponent move shifts the eval a
median of 0cp for the same reason, so the filter selected depth noise: 26 qualifying moves in 74
games and an unusable 24-move sample. Rewritten around opponent accuracy bands rather than tuned.

A third bug surfaced the same way: mate scores arrive as raw centipawns near 100000 (mate in 3
reads as 99997) and `_game_trajectory` only substitutes its sentinel when `is_mate` is set, so
one mate score turned a 200cp gift into a 99,913cp one. Fixed with an explicit `_clamp_eval()`
at +/-2000, matching the clamp `cp_loss` already carried.

All three bugs were caught by running the detectors against the real archive and distrusting
implausible output, not by reading the code. `_game_trajectory` gained `opp_cp_loss` and
`is_best_move` additively, since six modules consume it with the existing my-moves-only meaning
for `cp_loss`.
