import time
from pathlib import Path

from .generators import almost_sorted_gen, duplicates_gen, random_gen, reversed_gen
from .sorting import insert_sort, merge_sort

SORTERS = {"insert": insert_sort, "merge": merge_sort}

GENERATORS = {
    "random": random_gen,
    "reversed": reversed_gen,
    "almost_sorted": almost_sorted_gen,
    "duplicates": duplicates_gen,
}


def benchmark(sort: str, generator: str, n: int, seed: int = 67) -> float:
    """Measures the time the sorting algorithm takes to execute.
    Accepts a sorting algorithm (insert, merge), ...
    a method of generating a list (random, reversed, almost_sorted and duplicates), the length of this list and a seed.
    Starts counting time at the start of sorting.
    Returns time taken to sort."""

    gen = GENERATORS[generator]
    sorter = SORTERS[sort]

    original = gen(n, seed)

    to_sort = original.copy()

    start = time.perf_counter()
    sorter(to_sort)
    taken = time.perf_counter() - start

    return taken


SIZES = (100, 1000, 10000)
REPEATS = 5


def run_all(generator: str = "random") -> list[str]:
    """Runs every sorter on every size REPEATS times.
    Returns a markdown table as a list of lines, each cell holds the minimum time."""

    rows = ["| generator | size | sort | min time, s |", "|---|---|---|---|"]

    for size in SIZES:
        for sort in SORTERS:
            times = [benchmark(sort, generator, size) for _ in range(REPEATS)]
            rows.append(f"| {generator} | {size} | {sort} | {min(times):.6f} |")

    return rows


if __name__ == "__main__":
    table = "\n".join(run_all("random"))
    print(table)
    Path("benchmark.md").write_text(table + "\n", encoding="utf-8")
