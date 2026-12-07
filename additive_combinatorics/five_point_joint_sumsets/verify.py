"""Replay the full bounded search with integer bit masks and check the CSV."""

import argparse
import csv
from itertools import combinations, combinations_with_replacement
from math import comb
from pathlib import Path


HEADER = ["h2", "h3", "h4", "a1", "a2", "a3", "diameter"]
BOUND = 128
EXCEPTIONAL = {(15, 35, 70), (14, 30, 55), (15, 34, 65), (15, 35, 69)}


def multiset_profile(marks):
    return tuple(
        len({sum(terms) for terms in combinations_with_replacement(marks, j)})
        for j in (2, 3, 4)
    )


def shifted_profile(a, b, c, d):
    # Bit j records membership of j. The unshifted term uses the mark zero.
    one = 1 | (1 << a) | (1 << b) | (1 << c) | (1 << d)
    two = one | (one << a) | (one << b) | (one << c) | (one << d)
    three = two | (two << a) | (two << b) | (two << c) | (two << d)
    four = three | (three << a) | (three << b) | (three << c) | (three << d)
    return two.bit_count(), three.bit_count(), four.bit_count()


def replay(bound):
    first = {}
    visited = 0
    for d in range(4, bound + 1):
        for a, b, c in combinations(range(1, d), 3):
            profile = shifted_profile(a, b, c, d)
            if d <= 10 and profile != multiset_profile((0, a, b, c, d)):
                raise ValueError(f"shift check failed for {(0, a, b, c, d)}")
            first.setdefault(profile, (a, b, c, d))
            visited += 1
    if visited != comb(bound, 4):
        raise ValueError(f"incomplete enumeration: visited {visited} sets")
    return first, visited


def load_table(path, bound):
    table = {}
    previous = ()
    with path.open(newline="", encoding="ascii") as stream:
        rows = csv.reader(stream)
        if next(rows, None) != HEADER:
            raise ValueError("incorrect CSV header")
        for row in rows:
            h2, h3, h4, a, b, c, d = map(int, row)
            profile = (h2, h3, h4)
            if profile <= previous or not 0 < a < b < c < d <= bound:
                raise ValueError(f"invalid or misordered row: {row}")
            if multiset_profile((0, a, b, c, d)) != profile:
                raise ValueError(f"invalid witness: {row}")
            table[profile] = (a, b, c, d)
            previous = profile
    return table


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("table", type=Path)
    parser.add_argument("--bound", type=int, default=BOUND)
    args = parser.parse_args()
    if not 4 <= args.bound <= BOUND:
        parser.error("bound must be from 4 to 128")

    table = load_table(args.table, args.bound)
    actual, visited = replay(args.bound)
    if actual != table:
        for profile in sorted(actual.keys() | table.keys()):
            if actual.get(profile) != table.get(profile):
                raise ValueError(
                    f"profile {profile}: replay {actual.get(profile)}, table {table.get(profile)}"
                )

    diameter = max(marks[-1] for marks in actual.values())
    print(f"sets={visited} triples={len(actual)} maximum_minimum_diameter={diameter}")
    if args.bound == BOUND:
        if not EXCEPTIONAL <= actual.keys():
            raise ValueError("a rank-zero or rank-one profile has no bounded witness")
        fibres = {}
        for h2, h3, h4 in actual:
            fibres.setdefault((h2, h3), set()).add(h4)
        holes = {
            pair: sorted(set(range(min(values), max(values) + 1)) - values)
            for pair, values in fibres.items()
            if len(values) != max(values) - min(values) + 1
        }
        if len(actual) != 129 or len(fibres) != 32 or diameter != 41:
            raise ValueError("unexpected spectrum summary")
        if holes != {(13, 23): [32]} or fibres[13, 23] != {31, 33}:
            raise ValueError(f"unexpected internal gaps: {holes}")
        print("fibres=32 unique_internal_gap=(13,23,32)")


if __name__ == "__main__":
    main()
