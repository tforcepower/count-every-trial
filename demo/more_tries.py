"""How good does pure luck look when you try more often? No market data is used. Needs numpy.

  python3 demo/more_tries.py
"""
import numpy as np

rng = np.random.default_rng(2026)
DAYS, REPEATS = 250, 300


def sharpe(r):
    return r.mean(axis=-1) / r.std(axis=-1, ddof=1) * np.sqrt(252)


print("tries   best Sharpe ratio, on average   (every strategy is pure noise)")
for n in (1, 5, 20, 100, 1000):
    best = [sharpe(rng.normal(0.0, 0.01, (n, DAYS))).max() for _ in range(REPEATS)]
    print(f"{n:5d}   {round(float(np.mean(best)), 1) + 0.0:5.1f}")
