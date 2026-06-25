"""Custom data structure implementations."""

from typing import Any, Optional


class Stack:
    """A simple stack implementation using a list."""

    def __init__(self):
        self._items = []

    def push(self, item: Any) -> None:
        """Push an item onto the stack."""
        self._items.append(item)

    def pop(self) -> Any:
        """Remove and return the top item from the stack."""
        if self.is_empty():
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("Peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        """Check if the stack is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the stack."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the stack."""
        self._items.clear()


class Queue:
    """A simple queue implementation using a list."""

    def __init__(self):
        self._items = []

    def enqueue(self, item: Any) -> None:
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self) -> Any:
        """Remove and return the front item from the queue."""
        if self.is_empty():
            raise IndexError("Dequeue from empty queue")
        return self._items.pop(0)

    def front(self) -> Any:
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("Front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        """Check if the queue is empty."""
        return len(self._items) == 0

    def size(self) -> int:
        """Return the number of items in the queue."""
        return len(self._items)

    def clear(self) -> None:
        """Remove all items from the queue."""
        self._items.clear()


class LinkedListNode:
    """A node in a singly linked list."""

    def __init__(self, data: Any, next_node: Optional["LinkedListNode"] = None):
        self.data = data
        self.next = next_node


class LinkedList:
    """A singly linked list implementation."""

    def __init__(self):
        self._head: Optional[LinkedListNode] = None
        self._size = 0

    def prepend(self, data: Any) -> None:
        """Add an item to the front of the list."""
        new_node = LinkedListNode(data, self._head)
        self._head = new_node
        self._size += 1

    def append(self, data: Any) -> None:
        """Add an item to the end of the list."""
        new_node = LinkedListNode(data)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def remove(self, data: Any) -> bool:
        """Remove the first occurrence of data. Returns True if found."""
        if self._head is None:
            return False
        if self._head.data == data:
            self._head = self._head.next
            self._size -= 1
            return True
        current = self._head
        while current.next is not None:
            if current.next.data == data:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def find(self, data: Any) -> bool:
        """Check if data exists in the list."""
        current = self._head
        while current is not None:
            if current.data == data:
                return True
            current = current.next
        return False

    def to_list(self) -> list:
        """Convert the linked list to a Python list."""
        result = []
        current = self._head
        while current is not None:
            result.append(current.data)
            current = current.next
        return result

    def size(self) -> int:
        """Return the number of items in the list."""
        return self._size

    def is_empty(self) -> bool:
        """Check if the list is empty."""
        return self._size == 0
