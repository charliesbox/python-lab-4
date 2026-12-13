from .errors import InvalidFibonacciEntryError


def fibonacci(n: int) -> int:
    """This returns the value of a certain fibonacci sequence.
    Validates the given integer and only stores the 2 neighbour elemets while counting"""

    if not isinstance(n, int):
        raise InvalidFibonacciEntryError(f"This is not an integer: {n}")

    if n < 0:
        raise InvalidFibonacciEntryError(
            f"Fibonacci sequence element's number can't be negative: {n}"
        )

    if n == 0:
        return 0
    if n == 1:
        return 1

    a = 0
    b = 1
    i = 1

    while i < n:
        buff = a + b
        a = b
        b = buff
        i += 1
    return b
