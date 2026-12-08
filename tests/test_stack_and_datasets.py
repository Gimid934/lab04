"""Проверки стека и генераторов."""

import pytest

from src.datasets import DATASET_KINDS, generate_dataset
from src.stack import Stack


def test_stack() -> None:
    """Последний добавленный элемент извлекается первым."""
    stack: Stack[str] = Stack()
    assert len(stack) == 0
    assert not stack

    stack.push("first")
    assert stack
    assert stack.peek() == "first"
    assert len(stack) == 1
    stack.push("second")
    assert stack.peek() == "second"
    assert len(stack) == 2

    assert stack.pop() == "second"
    assert stack.peek() == "first"
    assert len(stack) == 1
    assert stack.pop() == "first"
    assert len(stack) == 0
    assert not stack


def test_empty_stack() -> None:
    """Проверить ошибки пустого стека."""
    stack: Stack[int] = Stack()
    with pytest.raises(IndexError):
        stack.pop()
    with pytest.raises(IndexError):
        stack.peek()


def test_dataset_seed() -> None:
    """Один seed даёт одинаковые наборы."""
    for kind in DATASET_KINDS:
        values = generate_dataset(kind, 150, seed=67)
        assert len(values) == 150
        assert values == generate_dataset(kind, 150, seed=67)
        assert values != generate_dataset(kind, 150, seed=68)
        assert generate_dataset(kind, 0, seed=67) == []
        assert len(generate_dataset(kind, 1, seed=67)) == 1


def test_dataset_shapes() -> None:
    """Проверить порядок элементов и наличие большого числа дубликатов."""
    size = 100
    seed = 67
    random_values = generate_dataset("random", size, seed)
    ordered = sorted(random_values)
    assert generate_dataset("sorted", size, seed) == ordered
    assert generate_dataset("reversed", size, seed) == ordered[::-1]
    nearly_sorted = generate_dataset("nearly_sorted", size, seed)
    assert sorted(nearly_sorted) == ordered
    changed = sum(left != right for left, right in zip(nearly_sorted, ordered))
    assert 0 < changed <= size // 10
    assert len(set(generate_dataset("duplicates", size, seed))) <= 5
