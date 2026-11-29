# Chess Study Log

Dated entries written by `/chess-review` (see `.claude/commands/chess-review.md`, `learning-system-plan.md` M2), run at the end of a session on whatever games were just played. Each entry: the self-review guess (written before engine output, per the four hard training rules in `learning-system-plan.md`), the engine's actual findings, and the gap between them -- the recorded gap is the board-reading metric this whole mechanism exists to track over time, per the M0-M6 build plan.

Resources/habits (book, lessons, etc.) stay in `tracker.md`'s Study Log section. This file is the per-session narrative record.

---

## 2026-11-02

First full session run of the system since it was built. 3 rapid games, 2 wins 1 loss, rating around 1203-1212. First rapid games played since Sept 13, ending a 7-week blackout.

### His self-review, before seeing any engine output

The five-question block was used for the first time (added earlier the same day). Answers were specific and move-numbered, not vague, which made them genuinely scorable.

- **Game 1 (win, black):** comfortable apart from "the fork I got into," which led to a counter-attack that worked. Would take back **Nf5** and play **Bxf3** instead, to open the white king and prevent the fork. Thought the final position was winning. No time burned. "Played it very well but didn't notice that fork."
- **Game 2 (win, white):** opening and middlegame comfortable, **endgame stressful, "felt like I couldn't convert a winning position."** Would take back **move 39**, which he felt gave the opponent's rook a good square and made the passed pawn dangerous. Winning once he took the bishop; tried to trade rooks to make conversion easier and "failed to trade all of them." Time consistent. Would watch for passed pawns more.
- **Game 3 (loss, black):** good opening, "key mistakes in the middlegame" lost it. Two candidates: **move 18** (missing a bishop capture of a rook) and **move 25** (left the f5 pawn hanging, giving up two pawns and control). **Move 16 fork won a pawn, "only a slight advantage"**; couldn't find the right plan, was thinking of rook to the g-file to break the pawns near the white king. Little time burned. Would play slower.

### What the engine found

| Game | Result | Cliffs | Worst |
|---|---|---|---|
| 1507 | win | 1 | move 15 `Bxg4`, 375cp, 6.1s (best: `Nxe3`) |
| 1508 | win | **0** | nothing, across 95 plies |
| 1509 | loss | 3 | move 31 `b6`, **775cp**, 4.5s (best: `Rb6`) |

No decay episodes in any game. Game 1509's other cliffs: move 25 `Qxb3` 361cp/11.4s (best `Qd7`), move 30 `Qg5` 369cp/6.8s (best `Qb5`).

Peak my-perspective eval: 1507 mate, 1508 mate, **1509 only +278** at move 17.

### Gap assessment

- **Q2, game 3: direct hit.** He named move 25 and the exact reason (abandoning f5). That is the engine's first cliff, same move, same mechanism: `Qxb3` grabbed the b-pawn and `Bxf5` followed. Precise self-diagnosis.
- **Q2, game 3: missed the one that lost the game.** Move 31 `b6` at 775cp is the largest error of the whole session and he never mentioned it, nor move 30 `Qg5`. His move-18 candidate was not a cliff at all, and on the moves as played White's 17.Re1 had already moved the rook off f1, so the capture he remembers missing was not actually available.
- **Q2, game 1: near miss in location, sound in cause.** He named Nf5 (move 12); the engine flagged `Bxg4` (move 15). But his reasoning identified the real setup, since 15.g4 forks the h5 bishop and the f5 knight at once. What he did not see is that the fork had an answer: `Nxe3` saved the material and `Bxg4` threw a piece for a pawn. He diagnosed the cause of the trouble and missed the escape from it.
- **Q2, game 2: named a move the engine thinks was fine.** Move 39 is clean. So is every other move in the game.
- **Q3, game 3: accurate.** "Only a slight advantage" against a measured peak of +278, just below the +300 bar. Good calibration.
- **Q3, game 2: wrong in the pessimistic direction, and this is the session's headline.** He felt he could not convert a winning position. The engine found **zero errors above 200cp in 95 plies**. He converted it cleanly and his own read of that was anxiety, not evidence.
- **Q4: he was right, and a tempting conclusion is wrong.** All four cliffs came in under 12s, which looks damning until his actual pace is checked: medians are 5.6s / 7.1s / 9.4s. Against that, the 6.1s cliff is exactly typical and the 11.4s one is slower than his norm. Only move 31 `b6` (4.5s against a 9.4s median) is genuinely quick. His "time was consistent" is a fair description of what happened.

### Patterns worth carrying

1. **The conversion anxiety is not matched by the conversion data.** The one long conversion this session was flawless, and he experienced it as a failure. Worth watching whether this repeats, because the whole learning system was built partly on "I fail to capitalize on leads," and today's single data point points the other way.
2. **In game 3 the plan was the error, not just the moves.** He stated his plan in Q3 (rook to the g-file, break the pawns near the white king) and `Qg5` at move 30 executes exactly that, while the queenside was collapsing. 361, 369 and 775cp all landed on the queenside story he was not watching. Drilling individual moves will not fix a wrong plan.
3. **Blunders are not coming from fast moves on this evidence.** Four cliffs, one of them fast. The M1 hypothesis gets weak and mixed support, not confirmation. Needs more sessions before any conclusion.
4. Clock remaining at the end: 449s, 141s, 122s of 600s. Game 1 used only a quarter of his clock, consistent with M0's verdict that he has time to spare.

---

## 2026-11-24

3 rapid games, 1 loss then 2 wins, rating 1191 -> 1202 -> 1212.

### His self-review, before seeing any engine output

- **Game 1 (loss, white, checkmated):** opening felt great, lost control in the middlegame, "defending a lot" then blundered a mate. Would take back **move 12** -- felt he left the bishop on a bad square and should have reinforced with **f4** instead, to keep the kingside pawn storm (f4, then g5, then the h-pawn) going. Also would take back the final blunder: played **queen takes bishop** instead of **queen takes rook**, which would have won material. Thought he was winning before move 12, and again before the final blunder. Most time burned reacting to Black's **b5**, trying to stop ...b4 and find a use for his own a-pawn as a shield against the a-file rook. Lesson: stick to the London's pawn-storm plan, don't blend it with a queen-and-bishop diagonal idea at the same time.
- **Game 2 (win, white, checkmate):** felt lost early in an unfamiliar French structure, fought back, endgame conversion "went really well, very satisfying" since conversion is usually the struggle. Would take back **move 9** -- walked into a fork he never saw. Would also take back **move 15** (played g3 to make Rxe6 safe from a discovered Bxh2+); wanted knight takes c4 instead, forking bishop and queen. Felt winning from **move 17** once he refused a queen trade and converted the material edge. Pace felt consistent and quick throughout. Lesson: play more solidly in unfamiliar openings, take more time early to get a good position.
- **Game 3 (win by resignation, black):** felt difficult the whole way, more in control near the end. **No move he'd take back.** Felt winning once he got an early pawn advantage, though it stayed close throughout; tried to play solid against White's h-file attack while slowly massing on the queenside. Most time spent on his very last move, checking for a White threat before opening the b-file. Would not play anything differently.

### What the engine found

| Game | Result | Cliffs | Worst |
|---|---|---|---|
| 1510 | loss | 4 | move 24 `Qxd7`, **1446cp**, 24.7s (best: `Qxc8+`) |
| 1511 | win | 1 | move 9 `Nb3`, 405cp, 6.5s (best: `c4`) |
| 1512 | win | 2 | move 26 `c5`, 288cp, 63.5s (best: `Ra8`) |

No decay episodes in any game. Game 1510's other cliffs: move 16 `f4` 305cp/10.9s, move 17 `a3` 296cp/7.6s (both best: `Nf3` -- the same miss twice). Game 1512's other cliff: move 13 `Bxh4` 257cp/7.3s (best: `h6`).

Peak eval in his favor: 1510 +446 (right before the Qxd7 collapse, then mate), 1511 crosses +300 at move 16 (Rxe6 wins material) and keeps climbing to mate, 1512 only crosses -300 (his favor, he's black) around move 22, consistent with "close throughout."

### Gap assessment

- **Q2, game 1: direct hit on the move that mattered most.** He named Qxc8+ over Qxd7 exactly -- same move, same reason, and it's the single biggest cliff of the whole session (1446cp).
- **Q2, game 1: the other guess doesn't land on a flagged moment.** His "move 12, should have played f4" names the right plan but the wrong timing -- f4 actually got played four moves later (move 16) and was itself the first cliff, because by then the position had transformed (pieces traded, opposite-side castling) and the engine wanted the knight redeployed (Nf3), not another pawn. The idea wasn't wrong when he first had it; it just didn't survive to when he executed it.
- **Q2, game 2: full hit.** Move 9 `Nb3` is the only cliff in the game, and his own explanation ("walked into a fork") is the exact mechanism -- Black's reply `c4` forks the knight on b3 and the bishop on d3 with one pawn.
- **Q2, game 2: a second correct call below the cliff line.** Move 15 `g3` wasn't a 200cp+ cliff, but the engine's actual best move there was `Nxc4` -- exactly what he proposed -- and g3 did cost real value (106cp), just under threshold. Named the right fix, understated the size of the problem.
- **Q2, game 3: the clean miss of the session.** Said no move to take back; engine found two (`Bxh4` 257cp, `c5` 288cp). Neither changed the result, but two real misses named as zero.
- **Q3, game 1: split verdict.** Wrong on "winning before move 12" -- eval never topped +111 there, nowhere near winning. Right on "winning before the final blunder" -- he was at +446 right before `Qxd7` threw it away.
- **Q3, game 2: hit, with a one-move offset.** Felt winning from move 17; the real swing (`Rxe6` winning material) landed at move 16. Within a move, counts as a hit.
- **Q3, game 3: hit.** "Close throughout, more in control near the end" matches the eval history -- no real margin until quite late in the game.
- **Q4: both of his longest-think calls were exactly right** (93.2s reacting to `b5` in game 1, 63.5s on the last move of game 3), and neither escaped cleanly -- one stayed under the cliff line, the other (`c5`) was a real 288cp miss despite the extra time.

### Patterns worth carrying

1. **Right plan, wrong moment, twice in one game.** Game 1's `f4`/`a3` cliffs are the same engine suggestion (`Nf3`) repeated -- he kept reaching for the pawn-storm plan after the position had already moved past it. Worth watching for: does the fix need to be "notice when a plan's expiry date has passed," not just "find the right move"?
2. **Slow moves are not a shield.** His two longest thinks of the session (93.2s, 63.5s) were his least-fast moves by a wide margin; one still produced a real cliff. Combined with three of the four cliffs in game 1 landing at average-to-slow speeds for him, this is the same finding as Nov 2: blunders are not reliably coming from fast moves. Two sessions in now with mixed-to-weak support for that hypothesis.
3. **Self-review accuracy was strong this session except in the one game he won most comfortably.** Direct or near-direct hits in games 1 and 2 (including naming the session's biggest blunder exactly), but a clean miss in game 3 -- the two real cliffs there cost nothing material in the end, which may be exactly why they didn't register as mistakes worth remembering.
4. Rating moved 1191 -> 1202 -> 1212 across the session (loss, then two wins).

### Drill block

Ran immediately after, regenerated with tonight's three games given priority in the draw (`drills.py --priority-game-ids 1510,1511,1512 --write`) -- 8 of the 20 drills came from tonight's archive. All 20 explanations hand-written and engine-verified before the board was built (15 had gone stale from the regeneration and needed fresh writing).

Session result: **14/20 overall.** Own-null (quiet positions): 5/7. Lichess puzzle pool: 5/5. Own-blunder positions: 4/8 -- the weakest category, which tracks: these are the positions where he already got it wrong once live, cold recall of the correct idea a second time clearly isn't automatic yet. Within the 8s target: 6/20 -- most answers came in over target, consistent with M3's design (the target is a stretch goal, not a cutoff).

No baseline session to compare this to yet -- first time the drill board has been run since the explanation-writing was finished. Worth tracking the own-blunder recovery rate (4/8 tonight) across future sessions as its own metric.

Omri asked to be reminded next time to read a Rozman chapter before playing games, rather than after -- the book block usually lands last in the routine (Play -> Self-review -> Engine pass -> Drill -> Book) but he wants it moved ahead of Play for the next session specifically.

---

## 2026-11-28

Read the Rozman "How to Win at Chess" pawns chapter before playing tonight, per last session's request. 3 rapid games, 2 losses then 1 win sandwiched between (order: loss, win, loss), rating path 1202 -> 1212 -> 1202.

### His self-review, before seeing any engine output

- **Game 1 (loss, black, checkmated):** never felt in it, mistakes from the first 5-6 moves made the rest hard to manage. Would take back **move 6** (lost the d-pawn), **move 21** (lost another pawn, but got a fork from the exchange -- didn't notice it was playable until it was there, thinks he should have taken the bishop instead of the rook), and **move 26** (kept the queen on the same square to defend the bishop, which let White's bishop later skewer queen and rook -- "pretty much lost the game"). Didn't feel winning at any stage except maybe the fork. Burned 20-30s on several moves with no clear plan, not weighing specific candidates. Lesson: be more careful in the opening -- an Exchange Caro-Kann line he hasn't played much, played too fast, lost confidence early.
- **Game 2 (win, white, opponent blunder/resignation):** felt bad from the start, faced something unfamiliar against his London. Would take back **move 6** (recaptured with the c-pawn, should have kept the c-file closed with the e-pawn), **move 11** (defended a knight he thought was in danger with the dark bishop, handing over material for nothing), and **move 21** (missed the opponent's idea of taking the f-pawn with check). Skipped Q3. Most uncertain moment was a Qb6 he wasn't sure was a real threat, pushed the b-pawn rather than calculate it out. Lesson: stop reflexively avoiding e-takes-d in the London to keep pawns together -- read the position instead.
- **Game 3 (loss, white, checkmated):** comfortable through the opening and early middlegame, lost control once pieces came off and he had to defend a backward b-pawn, missed the mate entirely. Would take back **move 15** (should have brought the rook all the way to h1, not partway), **move 23** (let the b-pawn become backward and a target -- should have played f3 instead), and **move 32** (should have captured the c-pawn, moved the king instead out of fear of the passed d-pawn). Felt winning until move 15, roughly even after, lost the edge when the backward b-pawn appeared. Most time on an early move that just kept the position stable, nothing major after that.

### What the engine found

| Game | Result | Cliffs | Decay | Worst |
|---|---|---|---|---|
| 1513 | loss (black) | 4 | none | move 24 `Nxf1`, 458cp, 5.8s (best: `Nxb3`) |
| 1514 | win (white) | 2 | none | move 11 `e4`, 337cp, 16.5s (best: `a3`) |
| 1515 | loss (white) | 3 | **yes** | move 35 `Ka4`, 493cp, 6.8s (best: `Kb3`) |

Game 1513's other cliffs: move 26 `Rfe8` 362cp/32.5s (best `Qb5`), move 30 `Rxc8` 393cp/1.8s (best `Qxc8`), move 31 `Be2` 217cp/40.8s (best `Qxd7`) -- all three about the same queen/rook coordination failure. Game 1514's other cliff: move 15 `Bxd2` 245cp/5.4s (best `Qxd2`). Game 1515's decay: +389 at move 11 down to -4 by move 26 (29 plies, no single moment over 200cp -- fifteen of his own moves each leaking a little, biggest single piece `Rh4` 115cp at move 13). Game 1515's other cliffs: move 32 `Kb3` 208cp/43.6s (best `dxc5`), move 33 `Kb4` 413cp/27.7s (best `Rf3`).

### Gap assessment

- **Q2, game 1: two for two on content, move numbers drifted.** His "move 21, the fork, should have taken the bishop" is the exact mechanism of the actual move-24 cliff (`Nxf1` vs `Nxb3`) -- right down to the piece choice. His "move 26, kept the queen on the same square" is an exact match, both move number and mechanism, for `Rfe8` vs `Qb5`.
- **Q2, game 2: move number lands, piece-level story unconfirmed.** He named move 11 as a problem (knight defended by the wrong piece); the engine's move-11 cliff is `e4` vs `a3`. Same moment flagged by both, but the specific mechanism he described doesn't obviously map onto a pawn push without the full game to check.
- **Q2, game 2: the other miss isn't in the data.** Move 21 (missed f-pawn check idea) isn't a flagged cliff -- either under 200cp or the threat wasn't as real as it felt.
- **Q2, game 3: three named moves, three real hits.** Move 15 ("should've gone all the way to h1") -- he played `Rh2` instead, exact thematic match, exact move number, sitting inside the decay window. Move 23 (backward b-pawn starting) lines up with `Bg3` (59cp) in the same window, move number exact. Move 32 (should've taken the c-pawn, moved the king instead, afraid of the d-pawn) is a direct hit on the flagged cliff `Kb3` vs `dxc5`, move number and reasoning both.
- **Q2, game 3: missed the two moves that actually caused the mate.** Move 33 `Kb4` (413cp, missing `Rf3`) and move 35 `Ka4` (493cp, the biggest blunder of the game, missing the simple `Kb3` back) went unmentioned. He caught the first domino and missed the two that knocked him out.
- **Q3, game 1: accurate.** No decay in this game -- it was a cliff cluster, not a bleed. He never felt a stable advantage except the fork, which matches: one tactical spike, erased within five of his own moves.
- **Q3, game 2: skipped.** Logged as skipped, not guessed.
- **Q3, game 3: a real hit on the hard failure mode.** "Winning until move 15, pretty even after, lost it to the backward b-pawn" matches the decay almost exactly (peak at move 11, bled out by move 26, with the bleed itself centered on pawn structure). Correctly read a slow bleed with zero engine data in hand -- the first clean hit on this pattern in the log so far.
- **Q4: weak this session, and inverted in game 3.** Game 1's "20-30s, no plan" loosely matches the 32.5s `Rfe8` think but misses that the biggest cliff (`Nxf1`, 458cp) was a 5.8s snap decision -- consistent with "didn't see the fork until it was there." Game 3 is the sharper miss: he recalled burning time early and nothing major after, but the real time sinks were 43.6s and 27.7s on the two king moves that lost the game, and the move that actually let the mate through (`Ka4`) took only 6.8s -- the opposite of what he remembered.

### Patterns worth carrying

1. **The slow-bleed pattern was self-diagnosed correctly for the first time.** Nov 2 and Nov 24 both showed this being the harder read; tonight's game 3 Q3 answer matched the decay almost exactly without any data in hand. Worth watching whether this generalizes or was a one-off against an unusually clean bleed.
2. **Clock-usage self-report inverted in the losing endgame.** Game 3: believed the time burn was early and flat after; actual burn was late, on the two moves that cost the game, with the final losing move played fast (6.8s) right before getting mated. Possible read: fatigue or a kind of resignation creeping in late in a 72-ply game, moving faster once already lost rather than before.
3. **A queen/rook coordination failure can cluster into three cliffs from one root cause.** Game 1's `Rfe8`/`Rxc8`/`Be2` sequence all trace back to not moving the queen on move 26 -- a single missed moment propagating into three separate flagged mistakes five moves apart.
4. Rating path 1202 -> 1212 -> 1202 (loss, win, loss) -- net flat for the session.
