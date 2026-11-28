"""Run every row of the manifests with inets and compare it with what is expected.

    python3 -m bench.check                 # every family
    python3 -m bench.check L90             # one family

A row says which table to load, the net as equations (inets.text), how to reduce it,
and what to expect: why it stops, how many interactions, the counts by rule where the
table counts them, and the net left, written back as equations. A field left out of
``expect`` is not checked. Exits 1 if any row fails, raises an error, or no row runs.
"""

import json
import sys
from pathlib import Path

import inets

from inets.text import read as build, same, write as show

ROOT = Path(__file__).resolve().parent.parent
_TABLES = {}


def table(path):
    if path not in _TABLES:
        _TABLES[path] = inets.System.load(ROOT / "tables" / path)
    return _TABLES[path]


def run(row):
    """``(net, free, result)`` for a row."""
    net, free = build(table(row["table"]), row["net"])
    cap = row.get("cap", 10 ** 6)
    schedule = row.get("schedule", "stack")
    if schedule in ("stack", "queue", "random"):
        result = net.reduce(schedule, max_interactions=cap)
    elif schedule == "rounds":
        result = net.reduce_in_rounds(max_interactions=cap)
    elif schedule.startswith("need "):
        result = net.reduce_by_need(free[schedule.split()[1]], max_interactions=cap)
    else:
        raise ValueError(f"{row['id']}: unknown schedule {schedule!r}")
    return net, free, result


def check(row):
    """A list of the ways a row failed; empty if it passed."""
    net, free, result = run(row)
    expect, wrong = row["expect"], []
    got = {
        "reason": result.reason,
        "interactions": result.interactions,
        "counts": result.counts,
        "net": show(net, free),
    }
    for key, want in expect.items():
        if key == "net":
            other, other_free = build(net.system, want)
            if not same(net, free, other, other_free):
                wrong.append(f"net: expected {want!r}, got {got['net']!r}")
        elif key not in got:
            wrong.append(f"{key}: not something a run reports")
        elif got[key] != want:
            wrong.append(f"{key}: expected {want!r}, got {got[key]!r}")
    return wrong


def rows(families=None):
    for path in sorted((ROOT / "manifests").glob("*.jsonl")):
        if families and path.stem not in families:
            continue
        for line in path.read_text().splitlines():
            if line.strip():
                yield json.loads(line)


def main(argv):
    failed = total = 0
    for row in rows(set(argv) or None):
        total += 1
        try:
            wrong = check(row)
        except Exception as e:  # a row that cannot be built or run fails; the rest still run
            wrong = [f"{type(e).__name__}: {e}"]
        if wrong:
            failed += 1
            print(f"FAIL {row['id']}")
            for w in wrong:
                print("     " + w)
        else:
            print(f"ok   {row['id']}")
    print(f"{total - failed} of {total} rows passed")
    if not total:
        print("no rows: is the family named right?")
    return 1 if failed or not total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
