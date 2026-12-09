import sys

from .constants import MAX_RECURSIVE_N
from .errors import UnsupportedTypeError
from .errors import UnsupportedValueError


def fibonacci_iterative(n: int) -> int:
    """Функция для итеративного подсчёта чисел Фибоначчи

    Args:
        n (int): номер числа, которое ищем

    Raises:
        UnsupportedTypeError: Число n не является целым
        UnsupportedValueError: Число n отрицательно

    Returns:
        int: число с номером n из посл-ти
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise UnsupportedTypeError(f"n должно быть int, получено {type(n).__name__}")
    if n < 0:
        raise UnsupportedValueError("n должно быть >= 0")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_recursive(n: int) -> int:
    """Функция, красиво 'упаковывающая' функцию _fib(n), с валидацией и заданным пределом рекурсии
    Args:
        n (int): номер числа

    Raises:
        UnsupportedTypeError: n не является целым числом
        UnsupportedValueError: n отрицательное
        UnsupportedValueError: n больше предела рекурсии

    Returns:
        int: необходимое число из последовательности
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise UnsupportedTypeError(f"n должно быть int, получено {type(n).__name__}")
    if n < 0:
        raise UnsupportedValueError("n должно быть >= 0")
    if n > MAX_RECURSIVE_N:
        raise UnsupportedValueError(
            f"n={n} превышает безопасный предел рекурсии "
            f"(MAX_RECURSIVE_N={MAX_RECURSIVE_N}, "
            f"sys.getrecursionlimit()={sys.getrecursionlimit()})"
        )
    return _fib(n)


def _fib(n: int) -> int:
    """Вспомогательная функция для рекурсивного подсчёта чисел Фибоначчи

    Args:
        n (int): номер числа

    Returns:
        int: _само число
    """
    if n < 2:
        return n
    return _fib(n - 1) + _fib(n - 2)


def bubble_sort(arr: list[int | float]) -> list[int | float]:
    """Функция сортировки пузырьком. Принимает неотсортированный список чисел (целых и/или вещественных), возвращает отсортированный по возрастанию список

    Args:
        arr (list[int | float]): Список чисел

    Raises:
        UnsupportedTypeError: Ошибка при попытке передать список с другими типами данных помимо чисел

    Returns:
        list: Отсортированный список чисел
    """
    n: int = len(arr)
    if n <= 1:
        return arr
    if not (all([isinstance(i, (int, float)) for i in arr])):
        raise UnsupportedTypeError(
            "Ошибка: в введённом списке есть объекты, не являющиеся вещественными или целыми числами"
        )
    else:
        for i in range(n - 1):
            swapped: bool = False
            for j in range(n - 1 - i):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
        return arr


def merge_sort(arr: list[int | float]) -> list[int | float]:
    """Функция эффективной merge-сортировки. Принимает список чисел, возвращает отсортированный (рекурсивно)

    Args:
        arr (list[int | float]): список чисел

    Raises:
        UnsupportedTypeError: при попытке передать список с объектами других типов

    Returns:
        list[int|float]: отсортированный с помощью вспомогательной функции список
    """
    if len(arr) <= 1:
        return arr
    if not (all([isinstance(i, (int, float)) for i in arr])):
        raise UnsupportedTypeError(
            "Ошибка: в введённом списке есть объекты, не являющиеся вещественными или целыми числами"
        )
    mid: int = len(arr) // 2
    left: int | float = merge_sort(arr[:mid])
    right: int | float = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left: list[int | float], right: list[int | float]) -> list[int | float]:
    """Вспомогательная функция для merge-сортировки. Принимает две части списка: левую и правую, возвращает целый список

    Args:
        left (list[int | float]): левая часть списка
        right (list[int | float]): правая часть списка

    Returns:
        list[int|float]: список
    """
    result: list[int | float] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
