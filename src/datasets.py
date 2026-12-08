"""Наборы данных для сортировок."""

from random import Random
from typing import Literal

DatasetKind = Literal["random", "sorted", "reversed", "nearly_sorted", "duplicates"]
DATASET_KINDS: tuple[DatasetKind, ...] = (
    "random",
    "sorted",
    "reversed",
    "nearly_sorted",
    "duplicates",
)


def generate_dataset(kind: DatasetKind, size: int, seed: int | None = None) -> list[int]:
    """Создать набор заданного вида и размера."""
    if size < 0:
        raise ValueError("Размер набора должен быть неотрицательным")
    if kind not in DATASET_KINDS:
        raise ValueError(f"Неизвестный вид набора: {kind}")

    random = Random(seed)
    if kind == "duplicates":
        return [random.randint(-2, 2) for _ in range(size)]

    values = [random.randint(-size, size) for _ in range(size)]
    if kind == "random":
        return values

    values.sort(reverse=kind == "reversed")
    if kind == "nearly_sorted" and size > 1:
        for _ in range(max(1, size // 20)):
            index = random.randrange(size - 1)
            values[index], values[index + 1] = values[index + 1], values[index]
    return values
