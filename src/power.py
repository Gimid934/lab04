"""Быстрое возведение в степень."""


def _validate_power(target: int, power: int) -> None:
    """Проверить основание и показатель."""
    if type(target) is not int or type(power) is not int:
        raise TypeError("Основание и показатель должны быть целыми числами")
    if power < 0:
        raise ValueError("Показатель должен быть неотрицательным")


def power_function(target: int, power: int) -> int:
    """Вычислить степень в цикле."""
    _validate_power(target, power)
    result = 1
    while power:
        if power % 2:
            result *= target
        power //= 2
        if power:
            target *= target
    return result


def power_recursive(target: int, power: int) -> int:
    """Вычислить степень рекурсивно."""
    _validate_power(target, power)
    return _power(target, power)


def _power(target: int, power: int) -> int:
    """Возвести в степень после проверки аргументов."""
    if power == 0:
        return 1
    half = _power(target, power // 2)
    result = half * half
    if power % 2:
        result *= target
    return result
