"""Çeşidləmə və rekursiya üzrə portfolio skeleti."""

from typing import Any, Callable, TypeVar

T = TypeVar("T")


def recursive_binary_sum(arr: list[int], left: int = 0, right: int | None = None) -> int:
    """Divide-and-Conquer üsulu ilə cəmin rekursiv hesablanması: O(n) vaxt, O(log n) stack."""
    if right is None:
        right = len(arr) - 1
    if left > right:
        return 0
    if left == right:
        return arr[left]
    mid = left + (right - left) // 2
    return recursive_binary_sum(arr, left, mid) + recursive_binary_sum(arr, mid + 1, right)


def insertion_sort_skeleton(items: list[T], key: Callable[[T], Any] | None = None) -> list[T]:
    """Insertion sort skeleti (Part 2-də tam implementasiya olunub)."""
    raise NotImplementedError("Tam implementasiya part2_ecommerce_engine/src/sorters.py faylındadır.")


def merge_sort_skeleton(items: list[T], key: Callable[[T], Any] | None = None) -> list[T]:
    """Merge sort skeleti (Part 2-də tam implementasiya olunub)."""
    raise NotImplementedError("Tam implementasiya part2_ecommerce_engine/src/sorters.py faylındadır.")


def quick_sort_skeleton(items: list[T], key: Callable[[T], Any] | None = None) -> list[T]:
    """Quick sort skeleti (Part 2-də tam implementasiya olunub)."""
    raise NotImplementedError("Tam implementasiya part2_ecommerce_engine/src/sorters.py faylındadır.")
