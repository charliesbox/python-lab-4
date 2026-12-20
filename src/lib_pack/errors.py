class LibError(Exception):
    """Common library error"""


class FibonacciError(LibError):
    """Common Fibonacci sequence error"""


class InvalidFibonacciEntryError(FibonacciError):
    """An invalid entry was given to Fibonacci sequence function"""


class SortingError(LibError):
    """Common Sorting error"""


class InvalidSortingTypeError(SortingError):
    """There was an invalid type in the given list to sort"""


class NotAListError(SortingError):
    """What's given to sort is not a list"""


class StackError(LibError):
    """Common stack error"""


class EmptyStackError(StackError):
    """Attempted impossible operation over an empty stack"""


class GeneratorError(LibError):
    """Common generator error"""


class InvalidAmountError(GeneratorError):
    """Invalid amount of integers demanded"""
