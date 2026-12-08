from .errors import UnsupportedTypeError


def bubble_sort(arr: list[int | float]) -> list[int | float]:
    """Функция сортировки пузырьком. Принимает неотсортированный список чисел (целых и/или вещественных)б возвращает отсортированный по возрастанию список

    Args:
        arr (list[int | float]): Список чисел

    Raises:
        UnsupportedTypeError: Ошибка при попытке передать список с другими типами данных помимо чисел

    Returns:
        list: Отсортированный список чисел
    """
    n: int = len(arr)
    if n == 0:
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
