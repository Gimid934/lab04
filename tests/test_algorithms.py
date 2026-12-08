"""Проверки быстрой степени и сортировок."""

from random import Random

import pytest

from src.power import power_function, power_recursive
from src.sorting import bubble_sort, merge_sort


def test_sorting_basic() -> None:
    """Проверить сортировку и сохранение исходного списка."""
    for sort in (bubble_sort, merge_sort):
        empty: list[int] = []
        result = sort(empty)
        assert result == []
        assert result is not empty
        assert sort([7]) == [7]
        assert sort([-4, -1, 0, 3]) == [-4, -1, 0, 3]
        assert sort([3, 0, -1, -4]) == [-4, -1, 0, 3]

        values = [2, -3, 2, -3, 0]
        assert sort(values) == [-3, -3, 0, 2, 2]
        assert values == [2, -3, 2, -3, 0]


def test_sorting_random() -> None:
    """Сравнить обе сортировки с sorted на случайных числах."""
    random = Random(67)
    for size in (2, 10, 100):
        for _ in range(10):
            values = [random.randint(-100, 100) for _ in range(size)]
            expected = sorted(values)
            assert bubble_sort(values) == expected
            assert merge_sort(values) == expected


def test_sorting_errors() -> None:
    """Проверить неверный тип списка или элемента."""
    for sort in (bubble_sort, merge_sort):
        with pytest.raises(TypeError):
            sort((1, 2))  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            sort([1, "2"])  # type: ignore[list-item]
        with pytest.raises(TypeError):
            sort([True])


def test_power_basic() -> None:
    """Проверить обе версии быстрой степени."""
    for power in (power_function, power_recursive):
        assert power(0, 0) == 1
        assert power(0, 5) == 0
        assert power(2, 10) == 1024
        assert power(-3, 7) == -2187
        assert power(-3, 8) == 6561


def test_power_errors() -> None:
    """Проверить отрицательный показатель и неверные типы."""
    for power in (power_function, power_recursive):
        with pytest.raises(ValueError):
            power(2, -1)
        with pytest.raises(TypeError):
            power(2, 1.5)  # type: ignore[arg-type]
        with pytest.raises(TypeError):
            power("2", 3)  # type: ignore[arg-type]
