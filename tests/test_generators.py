import pytest

from lib_pack.errors import InvalidAmountError
from lib_pack.generators import (
    almost_sorted_gen,
    duplicates_gen,
    random_gen,
    reversed_gen,
    sorted_gen,
)

GENERATORS = [random_gen, sorted_gen, reversed_gen, duplicates_gen, almost_sorted_gen]


@pytest.mark.parametrize("gen", GENERATORS)
def test_same_seed_gives_same_result(gen):
    assert gen(100, seed=7) == gen(100, seed=7)


@pytest.mark.parametrize("gen", GENERATORS)
def test_length_and_empty(gen):
    assert len(gen(25, seed=1)) == 25
    assert gen(0) == []


@pytest.mark.parametrize("gen", GENERATORS)
def test_negative_amount_raises(gen):
    with pytest.raises(InvalidAmountError):
        gen(-1)


def test_different_seeds_differ():
    assert random_gen(50, seed=1) != random_gen(50, seed=2)


def test_sorted_and_reversed():
    data = sorted_gen(100, seed=5)
    assert data == sorted(data)
    assert reversed_gen(100, seed=5) == sorted(data, reverse=True)


def test_duplicates_has_few_unique_values():
    assert len(set(duplicates_gen(500, seed=5))) <= 7


def test_almost_sorted_is_close_to_sorted():
    data = almost_sorted_gen(200, seed=5)
    assert sorted(data) == sorted_gen(200, seed=5)
