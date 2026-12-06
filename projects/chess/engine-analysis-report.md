# Engine analysis: what goes wrong, and what you fail to take

**Last refreshed:** see coverage line below.

Coverage: 74/1515 rapid 600 games analyzed (since the start of your archive). Re-run as more finish analyzing.

## Cliffs (single-move collapses >= 200cp)

Total: 285 across 74 games (3.85 per game).

Played in under 10s: 173/285 (61%).
By phase: {'middlegame': 170, 'endgame': 102, 'opening': 13}

### Worst 10 cliffs

- https://www.chess.com/game/live/172230799118 ply 60 (Re1+): -2000cp, 2.9s spent, phase=endgame
- https://www.chess.com/game/live/172369356488 ply 123 (Rh6): -2000cp, 3.8s spent, phase=middlegame
- https://www.chess.com/game/live/172370281416 ply 86 (Kh7): -2000cp, 10.3s spent, phase=endgame
- https://www.chess.com/game/live/172387334770 ply 33 (Qxc5): -2000cp, 16.1s spent, phase=endgame
- https://www.chess.com/game/live/172481931366 ply 77 (Rxd4): -2000cp, 13.8s spent, phase=endgame
- https://www.chess.com/game/live/172481931366 ply 79 (Rd2): -2000cp, 4.4s spent, phase=endgame
- https://www.chess.com/game/live/172481931366 ply 81 (Ne6): -2000cp, 9.4s spent, phase=endgame
- https://www.chess.com/game/live/172507847006 ply 98 (Qe4): -2000cp, 2.8s spent, phase=middlegame
- https://www.chess.com/game/live/172507847006 ply 106 (Kg6): -2000cp, 0.4s spent, phase=middlegame
- https://www.chess.com/game/live/172507847006 ply 110 (Ke5): -2000cp, 0.5s spent, phase=middlegame

## Decay episodes (lead >= 150cp eroding to <= 0cp over >= 10 plies, no single cliff)

Total: 5 across 74 games (0.07 per game).

Average span: 16 plies (median 12).
My moves inside decay windows played under 10s: 20/43 (47%).

### Worst 10 decay episodes (biggest eval swing lost)

- https://www.chess.com/game/live/188196085634 plies 22-51 (+389 -> -4, 29 plies, 15 of my moves in window)
- https://www.chess.com/game/live/173164141094 plies 26-45 (+223 -> -165, 19 plies, 10 of my moves in window)
- https://www.chess.com/game/live/172370281416 plies 47-58 (+289 -> -39, 11 plies, 6 of my moves in window)
- https://www.chess.com/game/live/173220379726 plies 48-60 (+240 -> 0, 12 plies, 6 of my moves in window)
- https://www.chess.com/game/live/172979389980 plies 3-13 (+157 -> -3, 10 plies, 6 of my moves in window)

## Direct answer: do blunders come from fast moves?

Average time spent on a cliff move: 11.2s (61% under 10s).
Average time spent on moves inside a decay window: see per-move breakdown above (47% under 10s) -- this is the comparison that matters, since decay moves are individually unremarkable but collectively bleed the lead.
## Where your cliffs start from

- From a position that was winning (>= +300): **94** (33%)
- From a position that was roughly level: **117** (41%)
- From a position that was already losing (<= -300): **73** (26%)

The 94 starting from a winning position are the expensive ones: something was already there to convert.

### Worst 5 wins thrown away in one move

- https://www.chess.com/game/live/172531461388 ply 68 (Rf1+, best was e3): +2000cp to -2000cp, 10.7s, phase=endgame
- https://www.chess.com/game/live/172558122568 ply 41 (Bxg6, best was Qxe6+): +2000cp to -2000cp, 16.9s, phase=endgame
- https://www.chess.com/game/live/172602179086 ply 74 (Qxf4, best was Qe4): +2000cp to -2000cp, 4.1s, phase=middlegame
- https://www.chess.com/game/live/187922386982 ply 47 (Qxd7, best was Qxc8+): +446cp to -2000cp, 24.7s, phase=endgame
- https://www.chess.com/game/live/172530492044 ply 116 (Kf3, best was h2+): +2000cp to +26cp, 2.2s, phase=endgame

## Gifts: their mistakes, and whether you took them

Your opponents made **171** mistakes of 200cp or more that actually handed you something, across 74 games (2.3 per game).
- Held on to it: **120** (70%)
- Gave it straight back within 4 plies: **51** (30%)

Time spent on your reply to the gift: 10.2s when you kept the advantage, 13.2s when you did not.

### Biggest gifts handed straight back

- https://www.chess.com/game/live/172530492044 ply 115: they played Kg1 (-2000cp), taking you +28cp to +2000cp. You replied Kf3 in 2.2s and it was +27cp two moves later.
- https://www.chess.com/game/live/172561503522 ply 77: they played Nc7 (-2000cp), taking you +85cp to +2000cp. You replied Be6 in 6.9s and it was +0cp two moves later.
- https://www.chess.com/game/live/172531461388 ply 39: they played Qxa7 (-2000cp), taking you +292cp to +2000cp. You replied Nd4 in 96.7s and it was +541cp two moves later.
- https://www.chess.com/game/live/172531461388 ply 65: they played Kd1 (-1011cp), taking you -442cp to +569cp. You replied Rxf2 in 3.5s and it was -480cp two moves later.
- https://www.chess.com/game/live/172507847006 ply 81: they played Qxa6 (-650cp), taking you +15cp to +665cp. You replied Qd5+ in 1.7s and it was -573cp two moves later.

## Does their last move change how well you play?

Every one of your moves, bucketed by how accurate the opponent's immediately preceding move was. This is the direct test of the stated root cause: if collapses came from thinking about the opponent's options under pressure, mistakes would cluster after they play WELL.

| Their previous move | Your moves | Your blunders | Your blunder rate | Your mean cp_loss |
|---|---:|---:|---:|---:|
| accurate (<= 20cp) | 1379 | 110 | 8.0% | 83.9 |
| loose (21-199cp) | 790 | 85 | 10.8% | 90.1 |
| a real mistake (>= 200cp) | 283 | 89 | 31.4% | 318.2 |

**The effect runs opposite to the hunch, and it is large.** You blunder at 31.4% right after the opponent makes a real mistake, against 8.0% after they play accurately, which is 3.9x. The dangerous moment is not when they are pressing you; it is the move right after they slip. That is the same finding the gifts section reports from the other direction, and it points at one concrete habit: when your opponent errs, slow down instead of speeding up.

## What kind of move do you blunder on?

Tags overlap on purpose: a capture that also gives check counts in both rows. "Quiet" means none of the others applied.

| Move type | Moves | Blunders | Rate | Mean cp_loss |
|---|---:|---:|---:|---:|
| check | 213 | 29 | 13.6% | 143.0 |
| quiet | 1704 | 208 | 12.2% | 119.5 |
| capture | 593 | 52 | 8.8% | 78.2 |
| recapture | 232 | 8 | 3.4% | 39.2 |
| promotion | 10 | 0 | 0.0% | 0.0 |

