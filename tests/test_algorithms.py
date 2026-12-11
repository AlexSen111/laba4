import pytest

from src.algorithm_pack.errors import EmptyStructureError
from src.algorithm_pack.errors import UnsupportedTypeError
from src.algorithm_pack.errors import UnsupportedValueError
from src.algorithm_pack.models import Stack
from src.algorithm_pack.models import bubble_sort
from src.algorithm_pack.models import fibonacci_iterative
from src.algorithm_pack.models import fibonacci_recursive
from src.algorithm_pack.models import generate_duplicates
from src.algorithm_pack.models import merge_sort
from src.algorithm_pack.models import nearly_sorted_array
from src.algorithm_pack.models import random_array
from src.algorithm_pack.models import reversed_array
from src.algorithm_pack.models import sorted_array


def test_fibonacci_iterative():
    assert fibonacci_iterative(0) == 0
    assert fibonacci_iterative(1) == 1
    assert fibonacci_iterative(10) == 55


def test_fibonacci_recursive():
    assert fibonacci_recursive(0) == 0
    assert fibonacci_recursive(1) == 1
    assert fibonacci_recursive(10) == 55


def test_fibonacci_equals():
    for n in range(0, 10):
        assert fibonacci_recursive(n) == fibonacci_iterative(n)


def test_fibonacci_bad_value():
    for n in range(-10, -1):
        with pytest.raises(UnsupportedValueError):
            fibonacci_iterative(n)
            fibonacci_recursive(n)


def test_fibonacci_bad_type():
    with pytest.raises(UnsupportedTypeError):
        fibonacci_iterative("10")
        fibonacci_recursive("10")
        fibonacci_iterative(None)
        fibonacci_recursive(None)
        fibonacci_iterative(True)
        fibonacci_recursive(True)


def test_recursion_limit():
    with pytest.raises(UnsupportedValueError):
        fibonacci_recursive(10000)


def test_sort_empty():
    assert bubble_sort([]) == []
    assert merge_sort([]) == []


def test_sort_single():
    assert bubble_sort([4]) == [4]
    assert merge_sort([4]) == [4]


def test_sorted_input():
    data = list(range(20))
    assert bubble_sort(data) == data
    assert merge_sort(data) == data
    assert data == list(range(20))


def test_reversed_input():
    data = list(range(20, 0, -1))
    assert bubble_sort(data) == list(range(1, 21))
    assert merge_sort(data) == list(range(1, 21))


def test_duplicates():
    data = [3, 1, 3, 2, 1, 2, 3]
    assert bubble_sort(data) == sorted(data)
    assert merge_sort(data) == sorted(data)


def test_negative():
    data = [-5, 3, -1, 0, 2, -10]
    assert bubble_sort(data) == sorted(data)
    assert merge_sort(data) == sorted(data)


def test_input_not_mutated():
    data = [3, 1, 2]
    out = bubble_sort(data)
    out1 = merge_sort(data)
    assert data == [3, 1, 2]
    assert out is not data
    assert out1 is not data


def test_bad_type():
    with pytest.raises(UnsupportedTypeError):
        bubble_sort("not a list")
        merge_sort("not a list")


def test_empty_stack():
    st = Stack()
    assert len(st) == 0
    assert bool(st) is False
    with pytest.raises(EmptyStructureError):
        st.pop()
    with pytest.raises(EmptyStructureError):
        st.peek()


def test_push_pop_lifo():
    st = Stack()
    st.push("a")
    st.push("b")
    st.push("c")
    assert len(st) == 3
    assert bool(st) is True
    assert st.peek() == "c"
    assert st.pop() == "c"
    assert st.pop() == "b"
    assert st.pop() == "a"
    assert not st


def test_peek_does_not_remove():
    st = Stack()
    st.push(42)
    assert st.peek() == 42
    assert len(st) == 1
    assert st.pop() == 42
    assert len(st) == 0


def test_push_after_empty():
    st = Stack()
    with pytest.raises(EmptyStructureError):
        st.pop()
    st.push(1)
    assert st.peek() == 1
    assert st.pop() == 1


def test_reproducibility():
    for gen in (random_array, sorted_array, reversed_array, nearly_sorted_array, generate_duplicates):
        a = gen(50, seed=123)
        b = gen(50, seed=123)
        assert a == b, f"{gen.__name__} не воспроизводим"


def test_size():
    for gen in (random_array, sorted_array, reversed_array, nearly_sorted_array, generate_duplicates):
        assert len(gen(37, seed=1)) == 37
        assert gen(0, seed=1) == []


def test_sorted_properties():
    assert sorted_array(100, seed=5) == sorted(sorted_array(100, seed=5))
    assert reversed_array(100, seed=5) == sorted(reversed_array(100, seed=5), reverse=True)
    assert len(set(generate_duplicates(1000, seed=5))) <= 6
