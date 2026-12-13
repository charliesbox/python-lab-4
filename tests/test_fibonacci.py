import pytest

from lib_pack.errors import InvalidFibonacciEntryError
from lib_pack.fibonacci import fibonacci_iter, fibonacci_rec


def test_iter():
    assert fibonacci_iter(0) == 0
    assert fibonacci_iter(1) == 1
    assert fibonacci_iter(6) == 8


def test_rec():
    assert fibonacci_rec(0) == 0
    assert fibonacci_rec(1) == 1
    assert fibonacci_rec(6) == 8


def test_iter_equals_rec():
    for n in range(15):
        assert fibonacci_iter(n) == fibonacci_rec(n)


def test_iter_negative_int():
    with pytest.raises(InvalidFibonacciEntryError):
        fibonacci_iter(-1)


def test_rec_negative_int():
    with pytest.raises(InvalidFibonacciEntryError):
        fibonacci_rec(-1)


def test_iter_string():
    with pytest.raises(InvalidFibonacciEntryError):
        fibonacci_iter("azaza")


def test_rec_string():
    with pytest.raises(InvalidFibonacciEntryError):
        fibonacci_rec("azaza")
