"""Запуск из корня проекта через python -m samples.main."""

from src.power import power_function, power_recursive
from src.sorting import bubble_sort, merge_sort
from src.stack import Stack


def main() -> None:
    """Пример работы алгоритмов и стека."""
    print("Степень в цикле", power_function(2, 10))
    print("Степень рекурсией", power_recursive(2, 10))

    values = [3, -1, 2]
    print("Пузырьковая сортировка", bubble_sort(values))
    print("Сортировка слиянием", merge_sort(values))

    stack: Stack[int] = Stack()
    stack.push(10)
    print("Вершина стека", stack.peek())
    stack.push(20)
    print("Снят со стека", stack.pop())


if __name__ == "__main__":
    main()
