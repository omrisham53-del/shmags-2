# Clock-usage patterns

Archive-wide timing patterns -- goes beyond a single game's longest/fastest move. See `scripts/chess/clock_patterns.py` and `projects/chess/learning-system-plan.md` M0.

## Does speed itself predict mistakes? (archive-wide, your own pace quartiles)

n=2771 moves. Your own time quartile cutoffs: [2.1, 4.9, 10.5]s.

- Q1 (fastest quarter): mean cp_loss 49.1, blunder rate 3.7% (n=711)
- Q2: mean cp_loss 103.8, blunder rate 10.9% (n=685)
- Q3: mean cp_loss 119.5, blunder rate 11.6% (n=683)
- Q4 (slowest quarter): mean cp_loss 131.7, blunder rate 14.7% (n=692)

### Phase-isolated: opening

- Q1 (fastest quarter): mean cp_loss 7.3, blunder rate 0.0% (n=183)
- Q2: mean cp_loss 13.2, blunder rate 0.6% (n=160)
- Q3: mean cp_loss 34.3, blunder rate 2.4% (n=167)
- Q4 (slowest quarter): mean cp_loss 49.7, blunder rate 4.8% (n=168)

### Phase-isolated: middlegame

- Q1 (fastest quarter): mean cp_loss 95.2, blunder rate 9.0% (n=357)
- Q2: mean cp_loss 131.4, blunder rate 13.2% (n=355)
- Q3: mean cp_loss 103.8, blunder rate 10.8% (n=351)
- Q4 (slowest quarter): mean cp_loss 106.3, blunder rate 14.9% (n=348)

### Phase-isolated: endgame

- Q1 (fastest quarter): mean cp_loss 47.7, blunder rate 4.7% (n=170)
- Q2: mean cp_loss 168.0, blunder rate 15.1% (n=172)
- Q3: mean cp_loss 158.5, blunder rate 14.6% (n=171)
- Q4 (slowest quarter): mean cp_loss 255.3, blunder rate 24.3% (n=169)

## Time pressure: does having LITTLE CLOCK LEFT itself predict mistakes?

n=2771 moves. Your own clock-remaining quartile cutoffs: [286.4, 430.5, 543.4]s.

- least clock remaining: mean cp_loss 177.4, blunder rate 15.0% (n=693)
- Q2: mean cp_loss 112.1, blunder rate 12.2% (n=694)
- Q3: mean cp_loss 88.5, blunder rate 11.7% (n=692)
- most clock remaining: mean cp_loss 24.3, blunder rate 1.7% (n=692)

## Clock parity: does being BEHIND your opponent's clock predict mistakes?

n=2771 moves. 'Roughly even' means within 30.0s of your opponent's clock.

- ahead on the clock: 21.0% of moves, mean cp_loss 134.8, blunder rate 12.5% (n=583)
- roughly even: 45.3% of moves, mean cp_loss 73.0, blunder rate 7.7% (n=1254)
- behind on the clock: 33.7% of moves, mean cp_loss 116.3, blunder rate 12.0% (n=934)

## Increment usage: do you bank it or burn it?

Not applicable -- no increment in the configured time control.

## Tilt: do you speed up and get worse right after a blunder?

Across 268 cliffs checked: **12.7% tilt** (faster and worse in the next 3 moves), 42.2% recovery (slower and held), 45.1% flat.

## Phase clustering: do your fastest moves pile up in one phase?

66/72 games (91.7%) show real clustering (ratio >= 1.3) in at least one phase. By phase when flagged: {'opening': 52, 'middlegame': 5, 'endgame': 24}

## Chronological drift: is time allocation changing as the archive gets more recent?

### earliest third (n=24 games)

- Phase time (s/game): {'opening': 52.5, 'middlegame': 207.5, 'endgame': 72.0}
- Clock remaining at milestones: {10: 540.3, 20: 405.5, 30: 297.2, 40: 208.5}

### middle third (n=24 games)

- Phase time (s/game): {'opening': 59.1, 'middlegame': 191.4, 'endgame': 76.7}
- Clock remaining at milestones: {10: 540.9, 20: 430.7, 30: 324.7, 40: 265.5}

### latest third (n=24 games)

- Phase time (s/game): {'opening': 51.8, 'middlegame': 151.9, 'endgame': 83.2}
- Clock remaining at milestones: {10: 537.2, 20: 421.2, 30: 310.1, 40: 260.0}

