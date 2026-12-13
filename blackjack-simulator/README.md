# Blackjack Simulator

An object-oriented blackjack game and Monte Carlo simulator in Python:
`Card`, `Deck`, `Player`, `Strategy` and `Dealer` classes, with pluggable
player strategies.

Part of a series of Python projects by an energy trader learning data science
properly — probability and simulation are the point.

## What it does

- Builds a 52-card deck of `Card` objects carrying suit, rank and value
- Deals player and dealer hands, runs player then dealer turns
  (dealer stands on 17)
- Strategies implemented: hit-under-17, a basic-strategy approximation
  (stand on 12–16 vs a weak dealer upcard), and a random strategy
- `simulation_run(n)` plays n games and reports win / loss / push rates

## Example result

10,000 simulated games, hit-under-17 strategy:

| Outcome | Rate |
|---|---|
| Player win | 39.9% |
| Push | 9.6% |
| Dealer win | 50.5% |

The house edge is real: even a sensible strategy loses more often than it
wins, because the player acts first and busts first.

## Running it

```bash
python blackjack.py
```

## Known limitations / next steps

- Aces always count as 11 (no soft-hand handling yet) — this inflates busts
- No splitting, doubling down, insurance or betting/bankroll simulation
- Compare strategies head-to-head over 100k+ games with confidence intervals
- Add card counting and test whether it actually moves the edge
