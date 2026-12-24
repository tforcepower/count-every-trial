"""One hundred tries of pure noise, two bars. How often is there a "winner"? No market data is used. Needs numpy.

  python3 demo/bar.py

Each line is 2000 rounds. In every round nothing works, so every winner is false.
"""
import math

import numpy as np

rng = np.random.default_rng(2026)
ROUNDS, TRIES = 2000, 100

# a strategy without an edge: its measured score is luck alone, a standard normal number
best = rng.normal(0.0, 1.0, (ROUNDS, TRIES)).max(axis=1)
p = np.array([0.5 * math.erfc(z / math.sqrt(2)) for z in best])

print("bar        rounds with at least one false winner")
for name, bar in (("5%", 0.05), ("0.05%", 0.05 / TRIES)):
    print(f"{name:8s}   {100 * (p < bar).mean():4.0f}%")
