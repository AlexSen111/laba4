# ЛР №4. Алгоритмический мини-пакет
Автор - Сенаторов Алексей
В данном пакете содержатся две сортировки (bubble_sort и merge_sort), две реализации вычисления чисел Фибоначчи, пять генераторов массивов данных и benchmark для вычисления времени сортировки данных. Результаты работы benchmark сохраняются в файл benchmark.csv
## Числа Фибоначчи
Нумерация начинается с нуля. F(0) = 0, F(1) = 1. Каждый следующий элемент равен сумме двух предыдущих.

```python
from .models import fibonacci_iterative, fibonacci_recursive
assert fibonacci_iterative(10) == fibonacci_recursive(10) == 55
```
Ограничение рекурсии Python. По умолчанию `sys.getrecursionlimit()` == *1000*. Максимальная глубина стека для `fibonacci_recursive(n)` равна `n + 1`, поэтому безопасный предел — `MAX_RECURSIVE_N` = 900. При n > 900 функция бросает `RecursionLimitExceeded`.

Важно: fibonacci_recursive — чистый рекурсивный спуск без мемоизации, его сложность `O(2^n)`. Практически применим при n <= *35*. Для больших n используйте fibonacci_iterative.
## Сортировки

Обе функции возвращают новый список и сохраняют исходный. Поддерживаются пустые списки, отрицательные числа и повторения.

```python
from models import bubble_sort, merge_sort

values = [-3, 2, 3, -2]
assert bubble_sort(values) == [-3, -2, 2, 3]
assert merge_sort(values) == [-3, -2, 2, 3]
```
## Стек

`Stack` работает по принципу LIFO. Последний добавленный элемент извлекается первым.

```python
from models import Stack

stack = Stack()
stack.push(1)
stack.push(2)
assert stack.peek() == 2
assert len(stack) == 2
assert stack.pop() == 2
assert bool(stack)
```

`peek()` сохраняет элемент, а `pop()` удаляет его. На пустом стеке оба метода вызывают `EmptyStructureError`. Для пустого стека `len` возвращает 0, а `bool` — `False`. Добавление и извлечение занимают O(1) амортизированно, остальные операции — O(1).
## Генераторы

Все функции для генерации принимают размер `n` и необязательный `seed`. При одинаковом фиксированном seed, размере и версии Python последовательность воспроизводится. Нулевой размер даёт пустой список, отрицательный вызывает `ValueError`, неверный тип размера и seed — `TypeError`.
