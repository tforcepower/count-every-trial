"""One idea, 100 settings, random price lines. No market data is used. Needs numpy.

  python3 demo/tune.py

The idea: be long when the price is above its own average of the last N days, short when it is below.
The price lines are random, so there is nothing to find. Year 1 picks the best N. Year 2 is a fresh year for the same N.
One line could be lucky, so the program does it for 300 lines and shows the average.
"""
import numpy as np

rng = np.random.default_rng(2026)
WARM_UP, DAYS, LINES, SETTINGS = 150, 250, 300, range(2, 102)


def daily(moves, n):
    price = np.cumsum(moves)
    sums = np.concatenate([[0.0], np.cumsum(price)])
    average = np.empty(len(price))
    average[: n - 1] = price[: n - 1]
    average[n - 1 :] = (sums[n:] - sums[:-n]) / n
    side = np.where(price > average, 1.0, -1.0)
    return np.concatenate([[0.0], side[:-1]]) * moves    # yesterday's side, today's move


def sharpe(r):
    return r.mean() / r.std(ddof=1) * np.sqrt(252)


first, second = [], []
for _ in range(LINES):
    moves = rng.normal(0.0, 0.01, WARM_UP + 2 * DAYS)
    results = [daily(moves, n) for n in SETTINGS]
    year1 = [sharpe(r[WARM_UP : WARM_UP + DAYS]) for r in results]
    best = int(np.argmax(year1))
    first.append(year1[best])
    second.append(sharpe(results[best][WARM_UP + DAYS :]))
print(f"random price lines                        {LINES}")
print(f"settings tried on each                    {len(SETTINGS)}")
print(f"best setting, year 1, average Sharpe      {np.mean(first):.2f}")
print(f"the same setting, year 2, average Sharpe  {np.mean(second):.2f}")
