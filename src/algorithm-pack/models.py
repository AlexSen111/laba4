from .errors import UnsupportedTypeError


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
