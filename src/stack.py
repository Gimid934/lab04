"""Стек на основе списка."""


class Stack[Item]:
    """Стек с порядком LIFO."""

    def __init__(self) -> None:
        """Создать пустой стек."""
        self._items: list[Item] = []

    def push(self, item: Item) -> None:
        """Добавить элемент на вершину."""
        self._items.append(item)

    def pop(self) -> Item:
        """Снять верхний элемент. Пустой стек вызывает IndexError."""
        return self._items.pop()

    def peek(self) -> Item:
        """Вернуть верхний элемент без извлечения. Пустой стек вызывает IndexError."""
        return self._items[-1]

    def __len__(self) -> int:
        """Вернуть количество элементов."""
        return len(self._items)
