"""Classify the (|2A|, |3A|) = (13, 23) fibre up to similarity."""

import csv
import sys
from itertools import combinations, combinations_with_replacement
from math import comb, gcd


def nonzero_minor(rows):
    for a, b, c in combinations(rows, 3):
        for i, j, k in combinations(range(4), 3):
            determinant = (
                a[i] * (b[j] * c[k] - b[k] * c[j])
                - a[j] * (b[i] * c[k] - b[k] * c[i])
                + a[k] * (b[i] * c[j] - b[j] * c[i])
            )
            if determinant:
                return True
    return False


def cubic_representatives(marks):
    # Drop the implicit multiplicity of zero, determined by the other four.
    representatives = {}
    differences = set()
    for terms in combinations_with_replacement(range(5), 3):
        value = sum(marks[i] for i in terms)
        exponent = tuple(terms.count(i) for i in range(1, 5))
        first = representatives.setdefault(value, exponent)
        if exponent != first:
            differences.add(tuple(x - y for x, y in zip(exponent, first)))
    return representatives, differences


def canonical(marks):
    divisor = gcd(*marks)
    primitive = tuple(mark // divisor for mark in marks)
    reflection = tuple(primitive[-1] - mark for mark in reversed(primitive))
    return min(primitive, reflection)


def main():
    classified = set()
    visited = 0
    for interior_and_end in combinations(range(1, 25), 4):
        visited += 1
        marks = (0, *interior_and_end)
        if len({sum(terms) for terms in combinations_with_replacement(marks, 2)}) != 13:
            continue
        cubes, relations = cubic_representatives(marks)
        if len(cubes) != 23:
            continue
        if not nonzero_minor(relations):
            raise ValueError(f"cubic active rank below three: {marks}")
        witness = canonical(marks)
        if witness[-1] > 12:
            raise ValueError(f"primitive diameter above twelve: {witness}")
        fourth = len({sum(terms) for terms in combinations_with_replacement(marks, 4)})
        classified.add((fourth, *witness))

    if visited != comb(24, 4):
        raise ValueError("incomplete enumeration")
    counts = {value: sum(row[0] == value for row in classified) for value in (31, 33)}
    if counts != {31: 1, 33: 15} or len(classified) != sum(counts.values()):
        raise ValueError(f"unexpected fibre: {sorted(classified)}")

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("h4", "a0", "a1", "a2", "a3", "diameter"))
    writer.writerows(sorted(classified))
    print(f"sets={visited} classes={len(classified)}", file=sys.stderr)


if __name__ == "__main__":
    main()
