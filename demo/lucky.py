"""100 "strategies" that are pure noise. No market data is used. Needs numpy.

  python3 lucky.py         the first year: find the winners
  python3 lucky.py fresh   the same 100 in a fresh year
"""
import sys

import numpy as np

rng = np.random.default_rng(2026)
N, DAYS = 100, 250
def sharpe(r): return r.mean(axis=1) / r.std(axis=1, ddof=1) * np.sqrt(252)
def tstat(r): return r.mean(axis=1) / (r.std(axis=1, ddof=1) / np.sqrt(r.shape[1]))
year1 = rng.normal(0.0, 0.01, (N, DAYS))          # mean 0: no edge by construction
year2 = rng.normal(0.0, 0.01, (N, DAYS))          # a fresh year for the same 100
s1, t1, s2, t2 = sharpe(year1), tstat(year1), sharpe(year2), tstat(year2)
best = int(s1.argmax()); passed = np.where(t1 > 1.645)[0]
if sys.argv[1:] == ["fresh"]:
    print(f"the winner of year 1        strategy {best:03d}")
    print(f"its Sharpe ratio, year 1    {s1[best]:.2f}")
    print(f"its Sharpe ratio, year 2    {s2[best]:.2f}")
    print(f"year-1 passes that pass again   {int((t2[passed] > 1.645).sum())} of {len(passed)}")
else:
    print(f"strategies tried            {N}   (each one is pure noise)")
    print(f"days in the backtest        {DAYS}")
    print(f"best Sharpe ratio           {s1[best]:.2f}   (strategy {best:03d})")
    print(f"pass a 5% test              {len(passed)} of {N}")
