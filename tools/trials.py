#!/usr/bin/env python3
"""trials.py: a ledger that counts every test you run.

  trials.py plan   LEDGER "IDEA" "DATA AND DATES" "PASS MARK"    write a trial down BEFORE it runs; prints its number
  trials.py result LEDGER NUMBER pass|fail|crashed "NOTE"        close it, once
  trials.py report LEDGER                                        the count that has to travel with every result

A changed setting is a new trial. The ledger only grows: nothing is edited or removed.
"""
import csv
import datetime
import os
import sys

FIELDS = ["n", "kind", "utc", "idea", "data", "pass_mark", "result", "note"]
RESULTS = ("pass", "fail", "crashed")


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%SZ")


def rows(path):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def add(path, **row):
    new = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS, delimiter="\t", restval="", lineterminator="\n")
        if new:
            w.writeheader()
        w.writerow(row)


def plan(path, idea, data, mark):
    if not (idea.strip() and data.strip() and mark.strip()):
        raise ValueError("idea, data and pass mark must all be written down first")
    n = 1 + sum(r["kind"] == "plan" for r in rows(path))
    add(path, n=n, kind="plan", utc=now(), idea=idea, data=data, pass_mark=mark)
    print(f"trial {n} is written down. Now run it.")
    return 0


def result(path, number, word, note):
    seen = rows(path)
    if word not in RESULTS:
        raise ValueError("the result is one of: " + ", ".join(RESULTS))
    if not any(r["n"] == number and r["kind"] == "plan" for r in seen):
        raise ValueError(f"trial {number} was never written down before it ran")
    if any(r["n"] == number and r["kind"] == "result" for r in seen):
        raise ValueError(f"trial {number} already has its result. A second look is a new trial")
    add(path, n=number, kind="result", utc=now(), result=word, note=note)
    print(f"trial {number}: {word}")
    return 0


def report(path):
    seen = rows(path)
    planned = [r["n"] for r in seen if r["kind"] == "plan"]
    got = {r["n"]: r["result"] for r in seen if r["kind"] == "result"}
    count = {w: sum(v == w for v in got.values()) for w in RESULTS}
    n = len(planned)
    if not n:
        print("no trial yet")
        return 0
    print(f"{count['pass']} passed out of {n} tried  (failed {count['fail']}, crashed {count['crashed']}, no result yet {n - len(got)})")
    print(f"If none of the {n} had an edge, a 5% test would still pass about {0.05 * n:.1f} of them by luck.")
    print(f"Chance of at least one lucky pass: {100 * (1 - 0.95 ** n):.0f}%")
    print(f"A pass mark that keeps this chance at 5% for {n} tries: p below {0.05 / n:.5f}")
    print("(These lines treat the tries as independent. Versions of one idea are not, so read them as a guide.)")
    return 0


def main(argv):
    try:
        if len(argv) == 5 and argv[0] == "plan":
            return plan(*argv[1:])
        if len(argv) == 5 and argv[0] == "result":
            return result(*argv[1:])
        if len(argv) == 2 and argv[0] == "report":
            return report(argv[1])
    except (OSError, ValueError, KeyError) as e:
        print(f"STOP: {e}")
        return 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
