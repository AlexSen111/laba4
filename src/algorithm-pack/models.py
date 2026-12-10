import random
import sys

from typing import Optional

from .constants import MAX_RECURSIVE_N
from .errors import EmptyStructureError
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
        raise ValueError(f"n должно быть int, получено {type(n).__name__}")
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
        int: само число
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


class Stack:

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item: object) -> None:
        self._items.append(item)

    def pop(self) -> object:
        if not self._items:
            raise EmptyStructureError("pop из пустого Stack")
        return self._items.pop()

    def peek(self) -> object:
        if not self._items:
            raise EmptyStructureError("peek из пустого Stack")
        return self._items[-1]

    def __len__(self) -> int:
        return len(self._items)

    def __bool__(self) -> bool:
        return bool(self._items)


def random_array(size: int, seed: Optional[int] = None, lo: int = -1000, hi: int = 1000) -> list[int]:
    if size < 0:
        raise ValueError("size >= 0")
    if lo > hi:
        raise ValueError("lo <= hi")
    rnd = random.Random(seed)
    return [rnd.randint(lo, hi) for _ in range(size)]


def sorted_array(size: int, seed: Optional[int] = None, lo: int = -1000, hi: int = 1000) -> list[int]:
    return sorted(random_array(size, seed, lo, hi))


def reversed_array(size: int, seed: Optional[int] = None, lo: int = -1000, hi: int = 1000) -> list[int]:
    return sorted(random_array(size, seed, lo, hi), reverse=True)


def nearly_sorted_array(
    size: int, seed: Optional[int] = None, swaps: Optional[int] = None, lo: int = -1000, hi: int = 1000
) -> list[int]:
    arr = sorted(random_array(size, seed, lo, hi))
    rnd = random.Random(seed)
    if swaps is None:
        swaps = max(1, size // 20)
    for _ in range(swaps):
        if size < 2:
            break
        i = rnd.randrange(size)
        j = rnd.randrange(size)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


def many_duplicates_array(size: int, seed: Optional[int] = None, distinct: int = 5) -> list[int]:
    if distinct < 1:
        raise ValueError("distinct >= 1")
    rnd = random.Random(seed)
    pool = [rnd.randint(-100, 100) for _ in range(distinct)]
    return [rnd.choice(pool) for _ in range(size)]
