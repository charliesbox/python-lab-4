import random

from .errors import InvalidAmountError


def random_gen(n: int, seed: int | None = None) -> list[int]:
    """Generates a set of n pseudorandom integers.
    If seed is given, uses it. If not, seed is random.
    Raises an InvalidAmountError if the requested amount of integers is negative.
    If requsted 0, returns an empty list."""

    if not isinstance(n, int) or n < 0:
        raise InvalidAmountError(f"Invalid amount of integers requested: {n}")

    gen = random.Random(
        seed
    )  # create a generator with a given seed. if seed wasn't given, it's random.

    result = []
    for i in range(n):
        result.append(gen.randint(-100000, 100000))

    return result


def sorted_gen(n: int, seed: int | None = None) -> list[int]:
    """Generates a sorted set of n pseudorandom integers.
    If seed is given, uses it. If not, seed is random.
    Raises an InvalidAmountError if the requested amount of integers is negative.
    If requsted 0, returns an empty list."""

    result = random_gen(n, seed)

    return sorted(result)


def reversed_gen(n: int, seed: int | None = None) -> list[int]:
    """Generates a reversed sorted set of n pseudorandom integers.
    If seed is given, uses it. If not, seed is random.
    Raises an InvalidAmountError if the requested amount of integers is negative.
    If requsted 0, returns an empty list."""

    result = sorted_gen(n, seed)
    result.reverse()

    return result


def duplicates_gen(n: int, seed: int | None = None) -> list[int]:
    """Generates a set of n pseudorandom integers.
    Expect a lot of duplicates, as the range of values is narrow.
    If seed is given, uses it. If not, seed is random.
    Raises an InvalidAmountError if the requested amount of integers is negative.
    If requsted 0, returns an empty list."""

    if not isinstance(n, int) or n < 0:
        raise InvalidAmountError(f"Invalid amount of integers requested: {n}")

    gen = random.Random(
        seed
    )  # create a generator with a given seed. if seed wasn't given, it's random.
    # we need a separate generator here because the range of values changes.

    result = []
    for i in range(n):
        result.append(gen.randint(-3, 3))

    return result


def almost_sorted_gen(n: int, seed: int | None = None) -> list[int]:
    """Generates an almost-sorted set of n pseudorandom integers.
    Some of adjacent elements will be swapped. Expect ~5% of unsorted elements, but at least one.
    If seed is given, uses it. If not, seed is random.
    Raises an InvalidAmountError if the requested amount of integers is negative.
    If requested 0, returns an empty list."""

    if not isinstance(n, int) or n < 0:
        raise InvalidAmountError(f"Invalid amount of integers requested: {n}")

    result = sorted_gen(n, seed)  # make an already-sorted list
    r_len = len(result)

    if r_len <= 1:
        return result

    toswap = round(r_len / 20)

    # make sure at least one will be swapped
    if toswap <= 0:
        toswap = 1

    # select an element with index between 1 or (len - 1) and swap with the one in front of it
    gen = random.Random(
        seed
    )  # this generator makes the same values as the one in random_gen(), so nothing breaks here
    for i in range(toswap):
        index = gen.randint(1, r_len - 1)
        result[index], result[index - 1] = result[index - 1], result[index]  # swap

    return result
