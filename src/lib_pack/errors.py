class LibError(Exception):
    """Common library error"""


class FibonacciError(LibError):
    """Common Fibonacci sequence error"""


class InvalidFibonacciEntryError(FibonacciError):
    """An invalid entry was given to Fibonacci sequence function"""


class SortingError(Exception):
    """Common Sorting error"""


class InvalidSortingTypeError(SortingError):
    """There was an invalid type in the given list to sort"""


class NotAListError(SortingError):
    """What's given to sort is not a list"""


class EmptyStackError(Exception):
    """Attempted impossible operation over an empty stack."""
