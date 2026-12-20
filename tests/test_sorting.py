import pytest

from lib_pack.errors import InvalidSortingTypeError
from lib_pack.generators import random_gen
from lib_pack.sorting import insert_sort, merge_sort

SORTERS = [insert_sort, merge_sort]

CASES = [
    [],
    [1],
    [1, 1],
    [2, 2, 2],
    [2, 3, 2],
    [1, 2, 3, 2],
    [1, 2, 3, 4],
    [4, 3, 2, 1],
    [5, -2, 5, 0],
    [-3, -1, -7, 0, -1],
]


@pytest.mark.parametrize("sorter", SORTERS)
@pytest.mark.parametrize("data", CASES)
def test_sorts_correctly(sorter, data):
    assert sorter(data) == sorted(data)


@pytest.mark.parametrize("sorter", SORTERS)
def test_random_data_matches_sorted(sorter):
    data = random_gen(300, seed=3)
    assert sorter(data) == sorted(data)


@pytest.mark.parametrize("sorter", SORTERS)
@pytest.mark.parametrize("data", [[], [1], [3, 1, 2], [2, 2, 1]])
def test_input_is_not_changed_and_result_is_new(sorter, data):
    before = data.copy()
    result = sorter(data)
    assert data == before
    assert result is not data


def test_insert_sort_wrong_element_type():
    with pytest.raises(InvalidSortingTypeError):
        insert_sort([1, "a", 3])
