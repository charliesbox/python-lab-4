from .errors import InvalidSortingTypeError, NotAListError


def insert_sort(original: list[int | float]) -> list[int | float]:
    """Accepts a list of integers or floats and returns a sorted copy of it.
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
