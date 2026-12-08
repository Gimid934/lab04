"""Пузырьковая сортировка и сортировка слиянием."""


def _copy_input(values: list[int]) -> list[int]:
    """Скопировать список целых чисел или вызвать TypeError."""
    if not isinstance(values, list) or any(type(value) is not int for value in values):
        raise TypeError("Ожидается список целых чисел")
    return values.copy()


def bubble_sort(values: list[int]) -> list[int]:
    """Отсортировать копию списка пузырьком."""
    result = _copy_input(values)
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for right in range(1, end + 1):
            left = right - 1
            if result[left] > result[right]:
                result[left], result[right] = result[right], result[left]
                swapped = True
        if not swapped:
            break
    return result


def merge_sort(values: list[int]) -> list[int]:
    """Отсортировать копию списка слиянием."""
    return _merge_sort(_copy_input(values))


def _merge_sort(values: list[int]) -> list[int]:
    """Рекурсивно отсортировать и слить две половины списка."""
    if len(values) < 2:
        return values

    middle = len(values) // 2
    left = _merge_sort(values[:middle])
    right = _merge_sort(values[middle:])
    result: list[int] = []
    left_index = right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    result.extend(left[left_index:])
    result.extend(right[right_index:])
    return result
