import pytest

from lib_pack.errors import EmptyStackError
from lib_pack.stack import Stack


def test_new_stack_is_empty():
    s = Stack()
    assert len(s) == 0
    assert not s


def test_add_peek_pop():
    s = Stack()
    s.add(1)
    s.add(2)
    assert len(s) == 2
    assert s
    assert s.peek() == 2
    assert len(s) == 2
    assert s.pop() == 2
    assert s.pop() == 1
    assert not s


def test_pop_empty_raises():
    with pytest.raises(EmptyStackError):
        Stack().pop()


def test_peek_empty_raises():
    with pytest.raises(EmptyStackError):
        Stack().peek()
