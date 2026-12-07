"""Exact spectral-gap and entry audit of the original q19 repair line."""

from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import lcm
from pathlib import Path
import argparse
import json

N, S, H = 303, 61, 242
A, B, C = 1, 2, 4
X = tuple(1 << p for p in range(3, 12))
Y = tuple(1 << p for p in range(12, 22))
XM, YM = sum(X), sum(Y)
TAU_MAX = Q(219061, 3080192)
P0 = Q(8421443, 65536)
TABLE_HASH = '65f2b0a5170e0a7585d4892c33d72aca7e4479d0e3484dc98ee32b0ad27f1105'
TABLE = (Path(__file__).resolve().parents[2] / 'six-downset-2'
         / 'q19-sharp-star-extension' / 'COEFFICIENTS.json')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def orbit(vertex):
    return vertex & 7, (vertex & XM).bit_count(), (vertex & YM).bit_count()


def pair_type(left, right):
    return tuple(sorted((left, right)))


def carrier():
    ground = (A, B, C) + X + Y
    all_pairs = (p + q for p, q in combinations(ground, 2))
    triples = {A + B + C}
    for point in X + Y:
        triples.update((A + B + point, A + C + point))
    triples.update(B + C + point for point in Y)
    return [0, *sorted(set(ground).union(all_pairs, triples))]


def comparison(vertices, source):
    data = source.read_bytes()
    require(sha256(data).hexdigest() == TABLE_HASH, 'defining table SHA-256')
    rows = json.loads(data)['free_pair_values']
    table = {}
    for row in rows:
        key = pair_type(*(tuple(t) for t in row['types']))
        reduced, remainder = divmod(row['numerator'], 31)
        require(remainder == 0 and key not in table, 'malformed defining entry')
        table[key] = Q(29 * reduced, 32768)
    require(len(table) == 143, 'defining type count')
    free_types = set()
    proper = vertices[1:]
    index = {v: i for i, v in enumerate(vertices)}
    L = [[Q(0) for _ in vertices] for _ in vertices]
    for v in proper:
        L[index[v]][index[v]] = Q(S)
    for v, w in combinations(proper, 2):
        if v & w or v == A or w == A:
            continue
        key = pair_type(orbit(v), orbit(w))
        free_types.add(key)
        L[index[v]][index[w]] = L[index[w]][index[v]] = 1 + table[key]
    require(free_types == set(table), 'table types versus original pairs')
    star = [index[v] for v in proper if v & A]
    for v in proper:
        if not v & A:
            i = index[v]
            # The original L has star-row sum S at each vertex.
            L[i][index[A]] = L[index[A]][i] = S - sum(L[i][j] for j in star)
    complete_empty(L)
    return L


def complete_empty(L):
    for i in range(1, N):
        L[i][0] = L[0][i] = N - sum(L[i][1:])
    L[0][0] = N - sum(L[0][1:])


def repaired(vertices, baseline, tau):
    L = [row.copy() for row in baseline]
    total = P0 + 38 * tau
    beta = (Q(13379, 16384) + tau) / 36
    eta = (Q(10683, 32768) + tau) / 9
    alpha = (Q(362147, 32768) + tau - 8 * beta) / 28
    yy, xx, x, y = (0, 0, 2), (0, 2, 0), (0, 1, 0), (0, 0, 1)
    trades = {
        (yy, yy): -alpha,
        pair_type(yy, (B + C, 0, 1)): -beta,
        pair_type((B, 0, 1), (C, 0, 1)): -eta,
        (xx, xx): total / 1512,
        (x, x): total / 72,
        (y, y): total / 180,
    }
    for i, j in combinations(range(1, N), 2):
        v, w = vertices[i], vertices[j]
        if not v & w:
            change = trades.get(pair_type(orbit(v), orbit(w)), 0)
            L[i][j] += change
            L[j][i] += change
    index = {v: i for i, v in enumerate(vertices)}

    def star_trade(star_vertex, outside, change):
        i, j, a = index[star_vertex], index[outside], index[A]
        require(not (star_vertex & outside or A & outside), 'trade support')
        L[i][j] += change
        L[j][i] += change
        L[a][j] -= change
        L[j][a] -= change

    for d in (v for v in vertices if orbit(v) in
              {(A, 0, 1), (A + B, 0, 1), (A + C, 0, 1), (A + B + C, 0, 0)}):
        for point in X:
            star_trade(d, point, (baseline[0][index[d]] - tau) / 9)
    for left, right in combinations(Y, 2):
        star_trade(A + B + C, left + right, -tau)
    complete_empty(L)
    return L


def audit_entries(vertices, baseline, L, tau):
    star = [i for i, v in enumerate(vertices) if v & A]
    nonstar = [i for i, v in enumerate(vertices) if v and not v & A]
    bad = {i for i in nonstar if baseline[i][0] < 0}
    require(len(star) == S and len(bad) == 75, 'star or bad-row count')
    deficit = -sum(baseline[i][0] for i in bad)
    loop = baseline[0][0] - S
    require((deficit - loop) / 2 == P0, 'mass intercept')
    allowed, active = 0, set()
    cost = Q(0)
    for i, v in enumerate(vertices):
        require(sum(L[i]) == N, 'row sum')
        require(sum(L[i][j] for j in star) == S, 'centered-star kernel')
        for j, w in enumerate(vertices):
            require(L[i][j] == L[j][i], 'symmetry')
            entry = L[i][j] - S * (i == j)
            if v & w:
                require(entry == 0, 'support')
            else:
                allowed += 1
                require(entry >= tau, 'original entry floor')
                if entry == tau:
                    active.add((v, w))
    require(allowed == 72817 and L[0][0] - S == tau, 'entry count or loop')
    require(all(L[i][0] == tau for i in bad), 'bad-row floors')
    for i, j in combinations(nonstar, 2):
        change = L[i][j] - baseline[i][j]
        bad_ends = (i in bad) + (j in bad)
        valid_sign = (change >= 0, change == 0, change <= 0)[bad_ends]
        require(valid_sign, 'individual repair sign')
        cost += max(change, 0)
    require(cost == P0 + 38 * tau, 'individual repair cost')
    return active


def dot(left, right):
    return sum(value * right.get(i, 0) for i, value in left.items())


def blocks(vertices, L):
    scale = lcm(*(x.denominator for row in L for x in row))
    scaled = [[int(scale * x) for x in row] for row in L]
    index = {v: i for i, v in enumerate(vertices)}
    orbits = defaultdict(list)
    for i, v in enumerate(vertices):
        orbits[orbit(v)].append(i)

    # A cycle and a transposition generate the permutations of each pool.
    for pool in (X, Y):
        for image in (pool[1:] + pool[:1], (pool[1], pool[0]) + pool[2:]):
            permutation = [index[(v & ~sum(pool)) + sum(q for p, q in zip(pool, image)
                                                        if v & p)] for v in vertices]
            require(all(scaled[i][j] == scaled[u][w]
                        for i, u in enumerate(permutation)
                        for j, w in enumerate(permutation)), 'pool equivariance')

    bases = {'constant': [], 'X standard': [], 'Y standard': []}
    for t, members in sorted(orbits.items()):
        if t in (orbit(0), orbit(A)):
            continue
        anchor = index[A] if t[0] & A else 0
        vector = dict.fromkeys(members, 1)
        vector[anchor] = -len(members)
        bases['constant'].append(vector)
        for label, (p, q) in (('X standard', X[:2]), ('Y standard', Y[:2])):
            contrast = {i: int(bool(vertices[i] & p)) - int(bool(vertices[i] & q))
                        for i in members}
            contrast = {i: value for i, value in contrast.items() if value}
            if contrast:
                bases[label].append(contrast)
    for label, pool in (('XX harmonic', X), ('YY harmonic', Y)):
        p, q, r, s = pool[:4]
        bases[label] = [{index[p + q]: 1, index[r + s]: 1,
                         index[p + r]: -1, index[q + s]: -1}]
    p, q = X[:2]
    r, s = Y[:2]
    bases['XY mixed'] = [{index[p + r]: 1, index[q + s]: 1,
                          index[p + s]: -1, index[q + r]: -1}]

    mult = (1, 8, 9, 27, 35, 72)
    require([len(basis) for basis in bases.values()] == [22, 8, 9, 1, 1, 1], 'block sizes')
    require(sum(len(basis) * m for basis, m in zip(bases.values(), mult)) == N - 2,
            'full residual dimension')
    result = {}
    for label, basis in bases.items():
        anchors = {0, index[A]} if label == 'constant' else set()
        representatives = [next(i for i in v if i not in anchors) for v in basis]
        require(all(v[r] in (-1, 1) and all(r not in w for w in basis if w is not v)
                    for r, v in zip(representatives, basis)), 'independent representatives')
        require(all(sum(v.values()) == 0 and sum(value for i, value in v.items()
                                                 if vertices[i] & A) == 0 for v in basis),
                'basis must be in the original residual space')
        images = [[sum(row[i] * value for i, value in v.items()) for row in scaled]
                  for v in basis]
        for image in images:
            coordinates = [image[r] * v[r] for r, v in zip(representatives, basis)]
            require(all(value == sum(c * v.get(i, 0) for c, v in zip(coordinates, basis))
                        for i, value in enumerate(image)), 'full original action')
        gram = [[dot(v, w) for w in basis] for v in basis]
        lower = [[sum(value * image[i] for i, value in v.items()) for image in images]
                 for v in basis]
        result[label] = (lower, gram, scale)
    return result


def negative_pivots(block, threshold, upper):
    lower, gram, scale = block
    n = len(gram)
    p, q = threshold.numerator, threshold.denominator
    matrix = [[q * (N * scale * gram[i][j] - lower[i][j] if upper else lower[i][j])
               - p * scale * gram[i][j] for j in range(n)] for i in range(n)]
    require(all(matrix[i][j] == matrix[j][i] for i in range(n) for j in range(n)),
            'symmetric shifted form')
    previous = 1
    negatives = 0
    for k in range(n):
        pivot = matrix[k][k]
        require(pivot != 0, 'zero leading minor at test shift')
        # Bareiss pivots are leading minors. Ratios give congruence signs.
        negatives += (pivot < 0) != (previous < 0)
        for i in range(k + 1, n):
            for j in range(i, n):
                numerator = matrix[i][j] * pivot - matrix[i][k] * matrix[k][j]
                quotient, remainder = divmod(numerator, previous)
                require(remainder == 0, 'nonexact Bareiss division')
                matrix[i][j] = matrix[j][i] = quotient
        previous = pivot
    return negatives


def check(source):
    # The first minor is positive and the second is negative. Checking signs
    # of minors alone would miscount on longer indefinite examples.
    sanity_block = ([[1, 2, 0], [2, 1, 0], [0, 0, 1]],
                    [[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1)
    require(negative_pivots(sanity_block, Q(0), False) == 1, 'signed-pivot control')
    vertices = carrier()
    require(len(vertices) == N, 'carrier size')
    baseline = comparison(vertices, source)
    brackets = ((48064232462, 1781226959833), (51519367666, 1776714805815))
    grid = 10**10
    records = []
    active_sets = []
    for tau, (lower_start, upper_start) in zip((Q(0), TAU_MAX), brackets):
        L = repaired(vertices, baseline, tau)
        active = audit_entries(vertices, baseline, L, tau)
        active_sets.append(active)
        spectrum = blocks(vertices, L)
        endpoint = {'tau': str(tau), 'active_ordered_floors': len(active)}
        for label, start, upper in (('lower', lower_start, False), ('upper', upper_start, True)):
            lo, hi = Q(start, grid), Q(start + 1, grid)
            counts_lo = [negative_pivots(b, lo, upper) for b in spectrum.values()]
            counts_hi = [negative_pivots(b, hi, upper) for b in spectrum.values()]
            require(counts_lo == [0, 0, 0, 0, 0, 0], 'failed lower isolation shift')
            require(counts_hi == [1, 0, 0, 0, 0, 0], 'failed upper isolation shift')
            endpoint[label] = {'scaled_interval': [start, start + 1],
                               'inertia_at_left': counts_lo, 'inertia_at_right': counts_hi}
        records.append(endpoint)

    start_active, end_active = active_sets
    limiters = {(0, p) for p in X} | {(p, 0) for p in X}
    require(end_active - start_active == limiters, 'recipe boundary limiters')
    require(len(start_active & end_active) == 211, 'permanent floor count')
    require(brackets[0][0] + 1 < brackets[1][0], 'lower-gap endpoint order')
    require(brackets[1][1] + 1 < brackets[0][1], 'upper-gap endpoint order')
    return {'size': N, 'allowed_ordered_positions': 72817, 'cost_intercept': str(P0),
            'cost_tau_coefficient': 38, 'tau_interval': ['0', str(TAU_MAX)],
            'block_order': list(spectrum), 'shift_denominator': grid,
            'gap_conversion_denominator': H, 'endpoints': records,
            'permanent_ordered_floors': 211, 'limiting_ordered_floors': len(limiters),
            'comparison_sha256': TABLE_HASH}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--table', type=Path, default=TABLE)
    arguments = parser.parse_args()
    print(json.dumps(check(arguments.table), indent=2))
