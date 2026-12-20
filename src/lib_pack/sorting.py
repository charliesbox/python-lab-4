from .errors import InvalidSortingTypeError, NotAListError


def insert_sort(original: list[int | float]) -> list[int | float]:
    """Accepts a list of integers or floats and returns a sorted copy of it.
    Uses insertion sort algorithm.
    Doesn't affect the original list, just the copy.
    Validates the given list and its contents"""

    # check this is a list
    if not isinstance(original, list):
        raise NotAListError(f"This is not a list: {original}")

    a = original.copy()

    # check whether its contets are integers or floats
    for check in a:
        if not isinstance(check, int | float):
            raise InvalidSortingTypeError(
                f"Invalid type in the list: {check}, {type(check)}"
            )

    for i in range(1, len(a)):
        current = a[i]
        j = i - 1

        while j >= 0 and current < a[j]:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = current

    return a


def merge(left: list[int | float], right: list[int | float]) -> list[int | float]:
    """This merges the two given list parts.
    Keeps comparing each element until one of the lists ends. Puts the rest into the end of the result."""
    result = []

    i = 0
    j = 0

    # compare while possible
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # just ONE of these will do something. or neither if lists were of the same length.
    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(original: list[int | float]) -> list[int | float]:
    """Accepts a list of integers or floats and returns a sorted copy of it.
    Uses merge sort algorithm.
    Doesn't affect the original list, just the copy.
    Keeps recursively splitting lists while possible.
    Stable, which means it keeps the original order of elements with same value."""

    # check if this is a list
    if not isinstance(original, list):
        raise NotAListError(f"This is not a list: {original}")

    a = original.copy()

    # check whether its contets are integers or floats
    for check in a:
        if not isinstance(check, int | float):
            raise InvalidSortingTypeError(
                f"Invalid type in the list: {check}, {type(check)}"
            )

    if (
        len(a) <= 1
    ):  # btw, this <= gives stability! if there're two elements with the same value, they keep original order
        return a

    mid = len(a) // 2

    # recursion lives here
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    # when done, just merge the lists in the end. PROFIT!!!!!!!
    return merge(left, right)
