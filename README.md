# Blackjack Simulator

A Python blackjack simulator that combines object-oriented game classes with
Monte Carlo simulation. It deals hands, applies a basic hit/stand strategy, and
reports the simulated outcome rates for a configurable number of games.

## Features

- `Card`, `Deck`, `Player`, `Strategy`, and `Dealer` classes
- 52-card deck construction and automatic deck shuffling
- Hit/stand player strategies:
  - Hit below 17
  - Basic strategy
  - Random hit strategy
- Dealer play that stands on 17 or higher
- Monte Carlo runner for repeated simulations
- Win, loss, and push percentages printed in the terminal

## Requirements

- Python 3
- No third-party packages

## Run the simulation

From the repository root:

```bash
cd blackjack-simulator
python blackjack.py
```

The default run plays 10,000 games and prints a summary such as:

```text
Total Simulation: 10000
Player Wins: 4062. Probability of Player Win: 40.62%
Dealer wins: 5070. Probability of Dealer Wins: 50.70%
Pushes: 868. Probability of a draw: 8.68%
```

## Run a custom simulation

Import `simulation_run` to choose the number of games:

```bash
cd blackjack-simulator
python -c "from blackjack import simulation_run; simulation_run(100000)"
```

It can also be called interactively:

```python
from blackjack import simulation_run

simulation_run(100000)
```

## Project structure

```text
.
├── README.md
└── blackjack-simulator/
    └── blackjack.py
```

## Current limitations

- Every ace is currently counted as 11
- The game does not implement splitting, doubling, insurance, or betting
- Strategies do not use a full strategy table
- Results are not accompanied by confidence intervals
- The nested repository layout is retained for compatibility

## Possible extensions

- Implement soft-hand and ace-adjustment logic
- Add complete basic strategy and card-counting strategies
- Support multi-deck and shoe-based games
- Compare strategies over many runs with confidence intervals
- Add unit tests and a command-line argument interface
