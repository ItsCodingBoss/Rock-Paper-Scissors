# Rock Paper Scissors Bot

A bot that learns an opponent's habits during a game and plays the move that beats what they're most likely to throw next. Built for the freeCodeCamp *Machine Learning with Python* certification, where the bot has to win at least 60% of games against each of four built-in opponents.

## How it works

The bot is a multi-order Markov predictor (`RPS.py`):

1. It records every move the opponent has played in the current match.
2. For pattern lengths 1 to 5, it looks at the opponent's last *n* moves and finds every earlier time that same sequence appeared, counting what the opponent played next.
3. It keeps only predictions backed by at least two past examples, then picks the one with the highest confidence (ties go to more samples, then longer patterns).
4. If no pattern qualifies yet, it falls back to the opponent's most frequent move.
5. It plays the counter to the predicted move.

Using several pattern lengths at once lets the same bot beat opponents with very different strategies, from fixed cycles to bots that react to its own last move.

## Results

1,000 games against each opponent (win rate counts decided games, ties excluded):

| Opponent | Strategy | Win rate |
|---|---|---:|
| quincy | fixed repeating cycle | 99.7% |
| kris | counters the bot's last move | 97.1% |
| mrugesh | counters the bot's most frequent move in its last 10 | 83.9% |
| abbey | learns which move the bot usually plays after each move | 64.3% |

All four freeCodeCamp unit tests pass.

## Run it

Pure Python, no dependencies.

```bash
python -m unittest test_module   # run the four tests
python main.py                   # play all four bots, then a short interactive game
```

`RPS_game.py` and `test_module.py` come from the freeCodeCamp starter and are unchanged; my work is in `RPS.py`.
