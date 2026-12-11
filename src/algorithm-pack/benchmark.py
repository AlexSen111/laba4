import csv
import statistics
import time

from .constants import REPEATS
from .constants import SEED
from .constants import SIZES
from .models import bubble_sort
from .models import generate_duplicates
from .models import merge_sort
from .models import nearly_sorted_array
from .models import random_array
from .models import reversed_array
from .models import sorted_array


def time_measure(func, data: list) -> tuple:
    """Функция для замера времени работы других функций

    Args:
        func (_type_): принимаемая функция
        data (list): данные для функции func
    Returns:
        tuple: кортеж из статистических значений
    """
    times = []
    for _ in range(REPEATS):
        data_copy = data.copy()
        start = time.perf_counter()
        func(data_copy)
        end = time.perf_counter()
        times.append((end - start) * 1000)
    median = statistics.median(times)
    mean = statistics.mean(times)
    minimum = min(times)
    maximum = max(times)
    return median, mean, minimum, maximum


def run_benchmark() -> list[dict]:
    """Функция для запуска бенчмарка. Собирает все статистические замеры и возвращает их в формате списка словарей для последующей передачи в формат csv

    Returns:
        list[dict]: список словарей со статистическими замерами
    """
    out_csv: str = "benchmark.csv"
    sortings = [bubble_sort, merge_sort]
    generators = [random_array, sorted_array, nearly_sorted_array, reversed_array, generate_duplicates]
    result: list[dict] = []
    for size in SIZES:
        for generator in generators:
            data = generator(size, SEED)
            for sort in sortings:
                median, mean, minimum, maximum = time_measure(sort, data)
                result.append(
                    {
                        "generator": generator.__name__,
                        "algorithm": sort.__name__,
                        "size": size,
                        "mean_sec": mean,
                        "median_sec": median,
                        "min_sec": minimum,
                        "max_sec": maximum,
                        "repeats": REPEATS,
                    }
                )
    _write_csv(result, out_csv)
    return result


def _write_csv(rows: list[dict], path: str) -> None:
    """Функция для записи всех готовых статистических замеров из run_benchmark() в формат csv

    Args:
        rows (list[dict]): данные из run_benchmark()
        path (str): путь к файлу, в который записываем
    """
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


run_benchmark()
