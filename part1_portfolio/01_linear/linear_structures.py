"""Xətti məlumat strukturları (Linked List, Stack, Queue) üçün portfolio skeleti."""

from typing import Any, Optional


class Node:
    """Tək bağlı siyahı düyünü."""

    def __init__(self, value: Any, next_node: Optional["Node"] = None) -> None:
        self.value = value
        self.next = next_node


class SinglyLinkedList:
    """Tək bağlı siyahı (Singly Linked List) skeleti."""

    def __init__(self) -> None:
        self.head: Optional[Node] = None
        self._size: int = 0

    def prepend(self, value: Any) -> None:
        """Başa O(1) vaxtda element əlavə edir."""
        self.head = Node(value, self.head)
        self._size += 1

    def find(self, target: Any) -> Optional[Node]:
        """Xətti axtarış: O(n)."""
        curr = self.head
        while curr is not None:
            if curr.value == target:
                return curr
            curr = curr.next
        return None

    def __len__(self) -> int:
        return self._size


class Stack:
    """LIFO prinsipi ilə işləyən yığın (Stack) skeleti."""

    def __init__(self) -> None:
        self._items: list[Any] = []

    def push(self, item: Any) -> None:
        """Yığının üstünə element qoyur: O(1) amortizasiyalı."""
        self._items.append(item)

    def pop(self) -> Any:
        """Üst elementi çıxarır: O(1)."""
        if self.is_empty():
            raise IndexError("Boş stack-dən pop etmək olmaz.")
        return self._items.pop()

    def peek(self) -> Any:
        """Üst elementi silmədən qaytarır."""
        if self.is_empty():
            raise IndexError("Stack boşdur.")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0


class Queue:
    """FIFO prinsipi ilə işləyən növbə (Queue) skeleti (halqa-bufer / iki stack)."""

    def __init__(self) -> None:
        self._in_stack: list[Any] = []
        self._out_stack: list[Any] = []

    def enqueue(self, item: Any) -> None:
        """Növbənin sonuna element əlavə edir: O(1)."""
        self._in_stack.append(item)

    def dequeue(self) -> Any:
        """Növbənin əvvəlindən element çıxarır: O(1) amortizasiyalı."""
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())
        if not self._out_stack:
            raise IndexError("Boş növbədən dequeue etmək olmaz.")
        return self._out_stack.pop()

    def is_empty(self) -> bool:
        return not self._in_stack and not self._out_stack
