# Algorithms Mini-Package

## Project Description

A small installable Python package `lib_pack` with algorithms and a benchmark.
- Fibonacci numbers, iterative and recursive.
- Two sorting algorithms: insertion sort and merge sort.
- Stack - a data structure with a documented error on an empty stack.
- Test data generators with a reproducible seed.
- A benchmark that compares the sorting algorithms and produces a `.md` table.


## Project Structure
```
src/lib_pack/
    errors.py       - exceptions
    fibonacci.py    - iterative and recursive Fibonacci
    sorting.py      - insert_sort() and merge_sort()
    stack.py        - Stack
    generators.py   - test data generators
    benchmark.py    - benchmark and Markdown report
tests/
    test_fibonacci.py
    test_sorting.py
    test_stack.py
    test_generators.py
pyproject.toml      - metadata
.pre-commit-config.yaml
```

## Fibonacci

Numbering starts from zero: `fibonacci(0) = 0`, `fibonacci(1) = 1`, `fibonacci(6) = 8`.

`fibonacci_iter(n)` - loop, keeps only the last two numbers to save ram
`fibonacci_rec(n)` - recursion, calls itself for `n - 1` and `n - 2`

Both raise `InvalidFibonacciEntryError` if `n` is not an integer or is negative.

### Python recursion limit (!)

Python limits the depth of recursive calls. The current limit is shown by `sys.getrecursionlimit()` and is **1000** by default. `fibonacci_rec(n)` goes about `n` levels deep, so a number close to the limit raises `RecursionError`.

## Sorting

| Function | Algorithm | Time | Stable? |
|----------|-----------|------|--------|
| `insert_sort(data)` | insertion sort | O(n^2) | yes |
| `merge_sort(data)` | merge sort | O(n log n) | yes |

- Both return a **new** sorted list. The input list is never touched.
- `list.sort` and `sorted` are not used.
- Empty lists, duplicates and negative numbers are supported.
- `insert_sort` accepts a list of `int`s and `float`s. Any other element raises `InvalidSortingTypeError`.

## Stack

`Stack`. The last added element is taken first. It can hold any type of objects.

| Method | Description |
|--------|-------------|
| `add(item)` | puts an element on top |
| `pop()` | removes the top element and returns it |
| `peek()` | returns the top element without removing it |
| `len(stack)` | number of elements |
| `bool(stack)` | `False` for an empty stack |

`pop()` and `peek()` on an empty stack raise `EmptyStackError`.

## Generators

All generators take the size `n` and an optional `seed`. The same `seed` always gives the same list; without a seed the result is random each time. Each generator uses its own `random.Random(seed)`, so the global random generator is not used.

| Function | Result |
|----------|--------|
| `random_gen(n, seed)` | random integers from -100000 to 100000 |
| `sorted_gen(n, seed)` | sorted in ascending order |
| `reversed_gen(n, seed)` | sorted in descending order |
| `almost_sorted_gen(n, seed)` | sorted, with about 5% of adjacent pairs swapped (at least one) |
| `duplicates_gen(n, seed)` | integers from -3 to 3, a lot of duplicates |

A negative or non-integer `n` raises `InvalidAmountError`; `n = 0` gives an empty list.

## Benchmark

First, install the package:

```bash
python -m lib_pack.benchmark
```

- Sizes: 100, 1 000 and 10 000 elements.
- Every measurement is repeated **5 times**; the table shows the **minimum** time.
- Data is generated before the timer starts, and every run sorts its own copy of the input.
- The result is printed and saved to `benchmark.md`.

Results on random data (default `seed=67`):

| generator | size | sort | min time, s |
|---|---|---|---|
| random | 100 | insert | 0.000137 |
| random | 100 | merge | 0.000311 |
| random | 1000 | insert | 0.015103 |
| random | 1000 | merge | 0.004227 |
| random | 10000 | insert | 1.680936 |
| random | 10000 | merge | 0.055911 |

## Error handling

All errors are custom exceptions that inherit from `LibError`:

LibError
├── FibonacciError
│   └── InvalidFibonacciEntryError — n is not an integer or is negative
├── SortingError
│   ├── InvalidSortingTypeError    — a list element has an unsupported type
│   └── NotAListError              — the given object is not a list
├── StackError
│   └── EmptyStackError            — pop() or peek() on an empty stack
└── GeneratorError
    └── InvalidAmountError         — wrong size requested from a generator

## Testing

The tests cover empty input, one element, sorted and reversed input, duplicates, negative numbers, a wrong input type, the unchanged input list, reproducibility of generators (same `seed`, same result), and the error on an empty stack.

```bash
python -m pytest
ruff check .
```

## Installation and Usage

### Clone the repository to your machine
```bash
git clone github.com/charliesbox/python-lab-4.git
cd python-lab-4
```

### Set up the virtual environment and install the package
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
pip install pytest ruff pre-commit
pre-commit install
```

### Usage
```python
from lib_pack.fibonacci import fibonacci_iter, fibonacci_rec
from lib_pack.generators import random_gen
from lib_pack.sorting import insert_sort, merge_sort
from lib_pack.stack import Stack

fibonacci_iter(6)  # 8
fibonacci_rec(6)  # 8

data = random_gen(10, seed=1)  # the same list on every run
merge_sort(data)  # new sorted list, data is unchanged

stack = Stack()
stack.add(1)
stack.add(2)
stack.peek()  # 2
stack.pop()  # 2
```
