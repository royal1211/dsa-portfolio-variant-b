"""Sıfırdan yazılmış çeşidləmə alqoritmləri (sorted/sort/heapq/bisect istifadə edilmir)."""

from typing import Any, Callable, TypeVar

T = TypeVar("T")


def _identity(item: T) -> T:
    return item


def _should_come_before(a_key: Any, b_key: Any, reverse: bool) -> bool:
    """a_key-in b_key-dən əvvəl gəlməli olub-olmadığını yoxlayır (ciddi müqayisə)."""
    return a_key > b_key if reverse else a_key < b_key


def insertion_sort(
    items: list[T],
    key: Callable[[T], Any] | None = None,
    reverse: bool = False,
) -> list[T]:
    """
    Sabit (stable) Insertion Sort alqoritmi.

    Vaxt mürəkkəbliyi: Ən yaxşı O(n), Orta/Ən pis O(n^2).
    Yaddaş mürəkkəbliyi: O(n) (yeni siyahı qaytarır), əlavə işçi yaddaş O(1).
    """
    key_fn = key or _identity
    result = list(items)
    keys = [key_fn(item) for item in result]

    for i in range(1, len(result)):
        current_item = result[i]
        current_key = keys[i]
        j = i - 1
        # Yerdəyişmə şərti ciddi (< / >) müqayisədir: bərabər açarlar (==) yerini dəyişmir,
        # buna görə eyni qiymətli məhsulların əvvəlki sırası qorunur (sabitlik mənbəyi).
        while j >= 0 and _should_come_before(current_key, keys[j], reverse):
            result[j + 1] = result[j]
            keys[j + 1] = keys[j]
            j -= 1
        result[j + 1] = current_item
        keys[j + 1] = current_key

    return result


def merge_sort(
    items: list[T],
    key: Callable[[T], Any] | None = None,
    reverse: bool = False,
) -> list[T]:
    """
    Sabit (stable) Merge Sort (Divide & Conquer) alqoritmi.

    Vaxt mürəkkəbliyi: Bütün hallarda O(n log n).
    Yaddaş mürəkkəbliyi: O(n).
    """
    key_fn = key or _identity
    n = len(items)
    if n <= 1:
        return list(items)

    decorated = [(key_fn(item), item) for item in items]

    def _merge(
        left: list[tuple[Any, T]], right: list[tuple[Any, T]]
    ) -> list[tuple[Any, T]]:
        merged: list[tuple[Any, T]] = []
        i = 0
        j = 0
        while i < len(left) and j < len(right):
            # Birləşdirmə addımında açarlar bərabər olduqda (right[j][0] == left[i][0])
            # _should_come_before False qaytarır və sol tərəfin elementi (left[i]) götürülür;
            # bu qayda eyni qiymətli elementlərin ilkin sırasını qoruyur (sabitliyin mənbəyi).
            if _should_come_before(right[j][0], left[i][0], reverse):
                merged.append(right[j])
                j += 1
            else:
                merged.append(left[i])
                i += 1
        while i < len(left):
            merged.append(left[i])
            i += 1
        while j < len(right):
            merged.append(right[j])
            j += 1
        return merged

    def _sort(arr: list[tuple[Any, T]]) -> list[tuple[Any, T]]:
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left_sorted = _sort(arr[:mid])
        right_sorted = _sort(arr[mid:])
        return _merge(left_sorted, right_sorted)

    return [item for _, item in _sort(decorated)]


def quick_sort(
    items: list[T],
    key: Callable[[T], Any] | None = None,
    reverse: bool = False,
) -> list[T]:
    """
    Median-of-three pivot və 3-lü bölmə (3-way partition) ilə Quick Sort.

    3-lü bölmə çoxlu təkrarlanan qiymətlər olduqda O(n^2) pisləşməsinin qarşısını alır.
    Kiçik hissəyə rekursiya + böyük hissədə iterasiya stek dərinliyini O(log n) saxlayır.
    Sabit deyil (not stable).
    """
    key_fn = key or _identity
    n = len(items)
    if n <= 1:
        return list(items)

    pairs = [(key_fn(item), item) for item in items]

    def _median_of_three_pivot(low: int, high: int) -> Any:
        mid = low + (high - low) // 2
        a, b, c = pairs[low][0], pairs[mid][0], pairs[high][0]
        if (a <= b <= c) or (c <= b <= a):
            return b
        if (b <= a <= c) or (c <= a <= b):
            return a
        return c

    def _quicksort_range(low: int, high: int) -> None:
        while low < high:
            # Median-of-three pivot seçimi: baş, orta və son elementlərin medianını götürürük ki,
            # artıq sıralı (artan/azalan) girişlərdə pis pivot seçilib O(n^2)-ə düşməsin.
            pivot = _median_of_three_pivot(low, high)
            # 3-way partition (Dutch National Flag) 3 zona yaradır:
            # [low..lt-1] < pivot, [lt..gt] == pivot, [gt+1..high] > pivot.
            # Swap əməliyyatları uzaq indeksləri (lt, i, gt) bir-biri ilə dəyişdirdiyi üçün
            # bərabər açarların ilkin nisbi sırası pozula bilər (qeyri-sabitliyin səbəbi).
            lt = low
            gt = high
            i = low
            while i <= gt:
                curr_key = pairs[i][0]
                if _should_come_before(curr_key, pivot, reverse):
                    pairs[lt], pairs[i] = pairs[i], pairs[lt]
                    lt += 1
                    i += 1
                elif _should_come_before(pivot, curr_key, reverse):
                    pairs[i], pairs[gt] = pairs[gt], pairs[i]
                    gt -= 1
                else:
                    i += 1

            # Yalnız kiçik alt-massivə rekursiya et, böyüyünü dövrdə davam etdir.
            if (lt - low) < (high - gt):
                _quicksort_range(low, lt - 1)
                low = gt + 1
            else:
                _quicksort_range(gt + 1, high)
                high = lt - 1

    _quicksort_range(0, n - 1)
    return [item for _, item in pairs]


if __name__ == "__main__":
    from models import Product

    demo_items = [
        Product(1, "Item-1", "Electronics", 20.0, 5.0, 10),
        Product(2, "Item-2", "Electronics", 10.0, 4.9, 10),
        Product(3, "Item-3", "Electronics", 20.0, 4.8, 10),
        Product(4, "Item-4", "Electronics", 30.0, 4.7, 10),
        Product(5, "Item-5", "Electronics", 20.0, 4.6, 10),
        Product(6, "Item-6", "Electronics", 10.0, 4.5, 10),
        Product(7, "Item-7", "Electronics", 20.0, 4.4, 10),
    ]
    print("Insertion:", [p.product_id for p in insertion_sort(demo_items, key=lambda p: p.price)])
    print("Merge    :", [p.product_id for p in merge_sort(demo_items, key=lambda p: p.price)])
    print("Quick    :", [p.product_id for p in quick_sort(demo_items, key=lambda p: p.price)])
