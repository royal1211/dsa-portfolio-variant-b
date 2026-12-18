"""Axtarış və heşləmə üzrə portfolio skeleti."""

from typing import Any, Optional


class HashTable:
    """Separate Chaining üsulu ilə sadə heş cədvəli skeleti."""

    def __init__(self, capacity: int = 16) -> None:
        self._capacity = max(4, capacity)
        self._buckets: list[list[tuple[Any, Any]]] = [[] for _ in range(self._capacity)]
        self._size = 0

    def _index(self, key: Any) -> int:
        return hash(key) % self._capacity

    def put(self, key: Any, value: Any) -> None:
        """Açar-dəyər cütü əlavə edir və ya yeniləyir: orta O(1)."""
        idx = self._index(key)
        bucket = self._buckets[idx]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key: Any, default: Optional[Any] = None) -> Any:
        """Açara görə dəyəri tapır: orta O(1)."""
        idx = self._index(key)
        for k, v in self._buckets[idx]:
            if k == key:
                return v
        return default

    def __len__(self) -> int:
        return self._size
