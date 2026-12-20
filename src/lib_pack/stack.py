from .errors import EmptyStackError


class Stack:
    """A stack datatype implementation. Any datatype is accepted.
    add, pop, peek, and dunder len and bool methods are available.
    In case an impossible operation over an empty stack is attempted, raises an EmptyStackError."""

    def __init__(self):
        self.items = []

    def add(
        self, item: object
    ) -> None:  # object means anything. you can put here whatever you want!
        """Adds an element on top of the stack. Any object is accepted."""

        self.items.append(item)

    def pop(self) -> object:
        """Pops the top element of the stack and returns it.
        In case the stack is empty, raises an EmptyStackError."""

        if len(self.items) == 0:
            raise EmptyStackError("Can't pop. The stack is empty.")

        answer = self.items[-1]
        self.items.pop()

        return answer

    def peek(self) -> object:
        """Returns the top element of the stack.
        In case the stack is empty, raises an EmptyStackError."""

        if len(self.items) == 0:
            raise EmptyStackError("Can't peek. The stack is empty.")

        return self.items[-1]  # [-1] gets the top element

    def __len__(self) -> int:
        return len(self.items)

    def __bool__(self) -> bool:
        return len(self.items) != 0
