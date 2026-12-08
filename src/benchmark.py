"""Замеры времени двух сортировок."""

import csv
from collections.abc import Callable, Iterator
from pathlib import Path
from statistics import median
from time import perf_counter

from src.constants import BENCHMARK_REPEATS, BENCHMARK_SEED, BENCHMARK_SIZES
from src.datasets import DATASET_KINDS, DatasetKind, generate_dataset
from src.sorting import bubble_sort, merge_sort


def _measure(sort: Callable[[list[int]], list[int]], values: list[int]) -> float:
    """Вернуть медиану длительности сортировки в секундах."""
    durations = []
    for _ in range(BENCHMARK_REPEATS):
        trial = values.copy()
        start = perf_counter()
        result = sort(trial)
        stop = perf_counter()
        del result
        durations.append(stop - start)
    return median(durations)


def benchmark_rows() -> Iterator[tuple[str, DatasetKind, int, int, float]]:
    """Собрать строки отчёта."""
    for size in BENCHMARK_SIZES:
        for kind in DATASET_KINDS:
            values = generate_dataset(kind, size, seed=BENCHMARK_SEED)
            for sort in (bubble_sort, merge_sort):
                seconds = _measure(sort, values)
                yield sort.__name__, kind, size, BENCHMARK_REPEATS, seconds


def main() -> None:
    """Сохранить отчёт CSV со следующим номером."""
    number = 1
    for path in Path().glob("bench_res_*.csv"):
        suffix = path.stem.removeprefix("bench_res_")
        if suffix.isascii() and suffix.isdecimal():
            number = max(number, int(suffix) + 1)

    while True:
        path = Path(f"bench_res_{number}.csv")
        try:
            report = path.open("x", encoding="utf-8", newline="")
        except FileExistsError:
            number += 1
        else:
            break

    with report:
        writer = csv.writer(report, lineterminator="\n")
        writer.writerow(("algorithm", "dataset", "size", "repeats", "median_seconds"))
        writer.writerows(benchmark_rows())
    print(path)


if __name__ == "__main__":
    main()
