"""Recompute the CAPT metrics from the embedded paths using only Python's standard library."""
import json
import math
from pathlib import Path
from statistics import mean

SIZE = 20
BASE = (10, 10)
LAST_STEP = 150
SEEDS = set(range(100, 120))


def position(cell):
    if type(cell) is not int or not 0 <= cell < SIZE * SIZE:
        raise ValueError(f"Invalid grid cell {cell!r}")
    return cell % SIZE, cell // SIZE


def footprint(x, y):
    """A UAV senses its own cell and all eight neighbours inside the grid."""
    for i in range(max(x - 1, 0), min(x + 2, SIZE)):
        for j in range(max(y - 1, 0), min(y + 2, SIZE)):
            yield i, j


def reachable(points, radius):
    """Start at the base and follow direct or relayed radio links."""
    frontier = [BASE]
    pending = set(points)
    while frontier:
        origin = frontier.pop()
        linked = {p for p in pending if math.dist(p, origin) <= radius}
        pending.difference_update(linked)
        frontier.extend(linked)
    return len(points) - len(pending)


def measure(config, run):
    walls = {position(cell) for cell in run["walls"]}
    if len(walls) != config["obstacles"] or BASE in walls:
        raise ValueError("Invalid obstacle map")
    if len(run["frames"]) != LAST_STEP + 1:
        raise ValueError("Expected the starting state and 150 moves")
    covered, fractions = set(), []
    distance, losses = 0.0, 0
    previous, last_count = [], 0
    for step, frame in enumerate(run["frames"]):
        points = [position(c) for c in frame]
        offline = config["failure"] is not None and step > config["failure"]
        if len(points) != config["n"] - int(offline):
            raise ValueError(f"Unexpected fleet size at step {step}")
        if len(points) != len(set(points)) or walls.intersection(points):
            raise ValueError(f"Collision at step {step}")
        for i, point in enumerate(points):
            if previous:
                length = math.dist(point, previous[i])
                if length > math.sqrt(2):
                    raise ValueError(f"Invalid move at step {step}")
                distance += length
            covered.update(footprint(*point))
        count = reachable(points, config["range"])
        losses += int(count < last_count)
        fractions.append(count / len(points))
        previous, last_count = points, count
    coverage = 100 * len(covered - walls) / (SIZE ** 2 - len(walls))
    return coverage, 100 * mean(fractions), distance, losses


def main():
    page = Path(__file__).with_name("index.html").read_text(encoding="utf-8")
    start = '<script type="application/json" id="saved-mission">'
    cases = json.loads(page.split(start, 1)[1].split("</script>", 1)[0])
    if len(cases) != 10 or sum(c["paper"] is not None for c in cases) != 9:
        raise ValueError("Expected nine study scenarios and one extra simulation")
    print(f"{'Experiment':28} {'Area %':>8} {'Link %':>8} {'Travel':>8} {'Losses':>8}   Reference")
    failed = []
    for case in cases:
        runs = case["runs"]
        if len(runs) != len(SEEDS) or {r["seed"] for r in runs} != SEEDS:
            raise ValueError(f"Unexpected seeds in {case['name']}")
        results = [measure(case, run) for run in runs]
        numbers = [f"{mean(values):.2f}" for values in zip(*results)]
        if case["paper"] is None:
            status = "Extra simulation"
        elif numbers == case["paper"]:
            status = "Match"
        else:
            status = "Mismatch"
            failed.append(case["name"])
        print(f"{case['name']:28} " + " ".join(v.rjust(8) for v in numbers) + "   " + status)
    if failed:
        raise SystemExit("Check these scenarios: " + ", ".join(failed))


if __name__ == "__main__":
    main()
