"""Enumerate the traces of the Eisfeld–Metsch equality models on one 4-space."""

from collections import Counter, defaultdict
from itertools import combinations


def lines(dimension):
    return {
        frozenset((left, right, left ^ right))
        for left, right in combinations(range(1, 1 << dimension), 2)
    }


def hyperplanes(dimension):
    return [
        frozenset(x for x in range(1, 1 << dimension) if (normal & x).bit_count() % 2 == 0)
        for normal in range(1, 1 << dimension)
    ]


def spreads(uncovered, quotient_lines):
    if not uncovered:
        yield ()
        return
    first = min(uncovered)
    for line in quotient_lines:
        if first in line and line <= uncovered:
            for remainder in spreads(uncovered - line, quotient_lines):
                yield (line, *remainder)


def quotient_map(center):
    pivot = center & -center
    section = [x for x in range(32) if x & pivot == 0]
    coordinates = {x: i for i, x in enumerate(section)}
    return [coordinates[x ^ center if x & pivot else x] for x in range(32)]


def plane_points(ambient_lines):
    points = set(range(1, 32))
    for line in ambient_lines:
        for x in points - line:
            yield line | {x} | {x ^ y for y in line}


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    ambient_lines = lines(5)
    planes = set(plane_points(ambient_lines))
    solids = hyperplanes(5)
    trace_space = frozenset(range(1, 16))
    quotient_spreads = list(spreads(frozenset(range(1, 16)), lines(4)))
    require(len(ambient_lines) == 155 and len(planes) == 155, "ambient spaces")
    require(len(quotient_spreads) == 56, "quotient spreads")

    counts = Counter()
    seven_line_marks = defaultdict(set)
    checked_cover = False
    for center in range(1, 32):
        project = quotient_map(center)
        lifted_lines = defaultdict(set)
        for line in ambient_lines:
            if center not in line:
                lifted_lines[frozenset(project[x] for x in line)].add(line)
        pencils = {
            solid: {line for line in ambient_lines if center in line and line <= solid}
            for solid in solids
            if center in solid
        }
        for spread in quotient_spreads:
            lifted = set().union(*(lifted_lines[line] for line in spread))
            for solid, pencil in pencils.items():
                model = lifted | pencil
                require(len(lifted) == 20 and len(pencil) == 7, "model cardinality")
                if not checked_cover:
                    require(all(any(line <= plane for line in model) for plane in planes), "plane coverage")
                    checked_cover = True

                trace = frozenset(line for line in model if line <= trace_space)
                degrees = Counter(x for line in trace for x in line)
                if center not in trace_space:
                    require(len(trace) == 5 and set(degrees.values()) == {1}, "complement trace")
                    counts["spread"] += 1
                    continue

                in_solid = {project[x] for x in solid}
                core_lines = [line for line in spread if line <= in_solid]
                require(len(core_lines) == 1, "unique spread line in the pencil quotient")
                core = frozenset(x for x in range(1, 32) if project[x] in core_lines[0] | {0})
                if solid == trace_space:
                    recovered = set().union(*(line for line in trace if center not in line)) | {center}
                    require(len(trace) == 11 and recovered == core, "trace through the pencil solid")
                    counts["pencil solid"] += 1
                    continue

                require(len(trace) == 7, "seven-line trace count")
                support = frozenset(degrees)
                if len(support) == 7:
                    require(support == core and support in planes, "full plane trace")
                    counts["full plane"] += 1
                else:
                    recovered_plane = {x for x, degree in degrees.items() if degree >= 2}
                    require(frozenset(recovered_plane) in planes, "plane recovered from degrees")
                    missing = [line for line in ambient_lines if line <= recovered_plane and line not in trace]
                    require(len(missing) == 2 and missing[0] & missing[1] == {center}, "center recovery")
                    counts["recoverable center"] += 1
                seven_line_marks[trace].add(center)

    for trace, marks in seven_line_marks.items():
        support = frozenset().union(*trace)
        if len(marks) > 1:
            require(support in planes, "ambiguous trace must be a full plane")
    require(any(len(marks) > 1 for marks in seven_line_marks.values()), "ambiguous trace control")
    require(checked_cover and counts["full plane"] and counts["recoverable center"], "trace controls")
    print(f"Quotient spreads: {len(quotient_spreads)}")
    print(f"Models checked: {counts.total()}")
    for name in ("spread", "full plane", "recoverable center", "pencil solid"):
        print(f"{name}: {counts[name]}")
    print(f"Distinct labelled seven-line traces: {len(seven_line_marks)}")

    bound = 118
    bounds = []
    for dimension in range(6, 10):
        denominator = (1 << (dimension - 1)) - 1
        numerator = ((1 << (dimension + 1)) - 1) * bound
        bound = (numerator + denominator - 1) // denominator
        bounds.append(bound)
    require(bounds == [484, 1960, 7887, 31641], "propagated lower bounds")
    print(f"Lower bounds in projective dimensions 6–9: {bounds}")


if __name__ == "__main__":
    main()
