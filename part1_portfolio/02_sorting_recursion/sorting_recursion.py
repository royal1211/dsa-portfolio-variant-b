"""Çeşidləmə və rekursiya üzrə portfolio modulu (tam işlək versiya)."""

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


def insertion_sort_basic(items: list[T], key: Callable[[T], Any] | None = None) -> list[T]:
    """Sadə, sabit Insertion Sort: ən yaxşı O(n), orta/ən pis O(n^2)."""
    key_fn = key or (lambda x: x)
    arr = list(items)
    for i in range(1, len(arr)):
        cur = arr[i]
        cur_k = key_fn(cur)
        j = i - 1
        while j >= 0 and key_fn(arr[j]) > cur_k:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = cur
    return arr


def merge_sort_basic(items: list[T], key: Callable[[T], Any] | None = None) -> list[T]:
    """Sadə, sabit rekursiv Merge Sort: bütün hallarda O(n log n)."""
    key_fn = key or (lambda x: x)
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort_basic(items[:mid], key=key_fn)
    right = merge_sort_basic(items[mid:], key=key_fn)

    merged: list[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if key_fn(left[i]) <= key_fn(right[j]):
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
