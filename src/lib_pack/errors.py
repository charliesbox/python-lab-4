class LibError(Exception):
    """Common library error"""


class FibonacciError(LibError):
    """Common Fibonacci sequence error"""


class InvalidFibonacciEntryError(FibonacciError):
    """An invalid entry was given to Fibonacci sequence function"""
