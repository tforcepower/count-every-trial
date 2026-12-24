"""Ninety-nine strategies are pure noise. One is really good. Who comes first? No market data is used. Needs numpy.

  python3 demo/needle.py

The good one has a true Sharpe ratio of 1. Each line is 2000 made-up worlds.
"""
import numpy as np

rng = np.random.default_rng(2026)
WORLDS, TRUE = 2000, 1.0

print("years of data   strategies   the good one comes first")
for years, n in ((1, 100), (4, 100), (4, 10), (10, 10)):
    # the measured Sharpe ratio is the true one plus luck; the luck shrinks with the square root of the years
    luck = rng.normal(0.0, 1.0 / np.sqrt(years), (WORLDS, n))
    luck[:, 0] += TRUE
    first = (luck.argmax(axis=1) == 0).mean()
    print(f"{years:13d}   {n:10d}   {100 * first:4.0f}%")
