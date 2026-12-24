# count-every-trial

Your backtest looks great. How many versions did you try first? This repository shows, on random numbers, how pure noise produces winners, and gives you a small ledger that counts every try.

**This is about research method. No market data, no real strategy and no result of mine is in here. It is not trading, investment or financial advice.**

## See it happen

Needs Python 3.9 or newer and numpy.

```
python3 demo/lucky.py
python3 demo/lucky.py fresh
```

One hundred "strategies", each one pure noise, with no edge by construction:

```
strategies tried            100   (each one is pure noise)
days in the backtest        250
best Sharpe ratio           2.07   (strategy 018)
pass a 5% test              5 of 100
```

The same hundred in a fresh year:

```
the winner of year 1        strategy 018
its Sharpe ratio, year 1    2.07
its Sharpe ratio, year 2    -1.91
year-1 passes that pass again   0 of 5
```

Nothing is hidden in the program and nothing cheats. It is a hundred tries and the habit of looking at the best one. The seed is fixed, so you get the same numbers; change `2026` in the program and look at other years.

Four more, each on random numbers only:

```
python3 demo/more_tries.py     how good pure luck looks after 1, 5, 20, 100 and 1000 tries
python3 demo/tune.py           one idea, 100 settings: the best setting, and the same setting a year later
python3 demo/needle.py         one good strategy among noise: how often it comes first
python3 demo/bar.py            100 tries of noise, a loose and a strict bar: how often there is a false winner
```

## Five rules

1. **Write the test down first.** The idea in one sentence, the data and dates, and the pass mark. A pass mark chosen after the result is not a pass mark.
2. **One line per trial, pass or fail.** The failures, the crashes, the ones you would rather forget. A changed setting is a new trial: ten values of one parameter are ten trials.
3. **The count travels with the result.** Never "it passed". Say "one pass out of forty".
4. **Keep data you have never touched.** Look at it once, at the end. If you look, change something and look again, that is a trial too.
5. **"Nothing passed" is a result.** Write it down. It stops you paying for the same idea twice.

## The ledger

No packages needed.

```
python3 tools/trials.py plan   trials.tsv "Idea in one sentence" "data and dates" "pass mark"
python3 tools/trials.py result trials.tsv 1 fail "note"
python3 tools/trials.py report trials.tsv
```

`plan` comes before the test. `result` works once for each trial and only if the trial was planned. `report` gives the count, and what luck alone would do with that many tries.

## What is in this repository

| Path | What it is |
|---|---|
| `demo/lucky.py` | The demonstration on random numbers |
| `demo/more_tries.py`, `demo/tune.py`, `demo/needle.py`, `demo/bar.py` | Four more: many tries, many settings, one good strategy among noise, two bars |
| `tools/trials.py` | The ledger |
| `templates/before-the-test.md` | One page to fill in before a test |
| `examples/trials.tsv` | A small ledger, made from the demonstration |
| `tests/` | `python3 -m unittest discover tests` |

## Limits

- Counting does not create an edge. A corrected test can still be wrong.
- The numbers in `report` treat the tries as independent. Versions of one idea are not, so they are a guide, not a proof.
- The ledger is a text file. It is as honest as the person who writes in it.

## Licence

MIT. See [LICENSE](LICENSE).
