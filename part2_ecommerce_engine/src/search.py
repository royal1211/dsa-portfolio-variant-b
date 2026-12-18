"""Sıfırdan yazılmış ikili axtarış və aralıq axtarışı (bisect/sorted istifadə edilmir)."""

from typing import Callable

from .models import Product
from .sorters import insertion_sort, merge_sort, quick_sort


def lower_bound_price(sorted_products: list[Product], min_price: float) -> int:
    """
    Qiyməti `min_price`-dan böyük və ya bərabər (>=) olan ilk indeksin tapılması: O(log n).
    `sorted_products` qiymətə görə artan sırada olmalıdır.
    `binary_range_search` bu indeksi aralığın daxil olan başlanğıc sərhədi kimi istifadə edir.
    """
    low = 0
    high = len(sorted_products)
    while low < high:
        mid = low + (high - low) // 2
        # Ciddi kiçik (<) olduqda sol sərhədi irəli çəkirik; bərabərlik halında sol hissədə daha erkən indeks qala bilər.
        if sorted_products[mid].price < min_price:
            low = mid + 1
        else:
            high = mid
    return low


def upper_bound_price(sorted_products: list[Product], max_price: float) -> int:
    """
    Qiyməti `max_price`-dan ciddi şəkildə böyük (>) olan ilk indeksin tapılması: O(log n).
    `sorted_products` qiymətə görə artan sırada olmalıdır.
    `binary_range_search` bu indeksi Python dilimləməsinin [start:end] xaric olan son sərhədi kimi işlədir.
    """
    low = 0
    high = len(sorted_products)
    while low < high:
        mid = low + (high - low) // 2
        # Kiçik-bərabər (<=) olduqda sol sərhədi irəli çəkirik ki, max_price-a bərabər bütün elementlər daxil qalsın.
        if sorted_products[mid].price <= max_price:
            low = mid + 1
        else:
            high = mid
    return low


def binary_search_exact_price(
    sorted_products: list[Product], target_price: float
) -> int:
    """
    Qiymətə görə dəqiq ikili axtarış: O(log n).
    Tapılmazsa -1 qaytarır.
    """
    low = 0
    high = len(sorted_products) - 1
    while low <= high:
        mid = low + (high - low) // 2
        mid_price = sorted_products[mid].price
        if mid_price == target_price:
            return mid
        if mid_price < target_price:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def binary_range_search(
    sorted_products: list[Product], min_price: float, max_price: float
) -> list[Product]:
    """
    Qiyməti [min_price, max_price] aralığında olan məhsulları O(log n + k) vaxtda qaytarır.
    `lower_bound_price` ilk >= min_price indeksini (daxil), `upper_bound_price` isə
    ilk > max_price indeksini (xaric) tapdığı üçün `sorted_products[start:end]` tam [min_price, max_price] dilimini verir.
    """
    if not sorted_products or min_price > max_price:
        return []
    start = lower_bound_price(sorted_products, min_price)
    end = upper_bound_price(sorted_products, max_price)
    return sorted_products[start:end]


_SORT_ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
}

_SORT_KEYS: dict[str, Callable[[Product], float | int | str]] = {
    "price": lambda p: p.price,
    "rating": lambda p: p.rating,
    "sales_count": lambda p: p.sales_count,
    "name": lambda p: p.name.lower(),
    "product_id": lambda p: p.product_id,
}


def query_products(
    products: list[Product],
    min_price: float | None = None,
    max_price: float | None = None,
    category: str | None = None,
    min_rating: float = 0.0,
    sort_by: str = "price",
    algorithm: str = "merge",
    reverse: bool = False,
) -> list[Product]:
    """
    E-ticarət kataloqunda filtrləmə, qiymət aralığı axtarışı və çeşidləmə mühərriki.
    """
    if algorithm not in _SORT_ALGORITHMS:
        raise ValueError(f"Naməlum çeşidləmə alqoritmi: {algorithm}")
    if sort_by not in _SORT_KEYS:
        raise ValueError(f"Naməlum çeşidləmə sahəsi: {sort_by}")

    sorter = _SORT_ALGORITHMS[algorithm]

    # Qiymət aralığı verilibsə, əvvəlcə qiymətə görə artan çeşidləyib binary range search edirik.
    if min_price is not None or max_price is not None:
        lo = 0.0 if min_price is None else min_price
        hi = float("inf") if max_price is None else max_price
        price_sorted = sorter(products, key=_SORT_KEYS["price"], reverse=False)
        candidates = binary_range_search(price_sorted, lo, hi)
    else:
        candidates = list(products)

    filtered = [
        p
        for p in candidates
        if (category is None or p.category.lower() == category.lower())
        and p.rating >= min_rating
    ]

    if sort_by == "price" and not reverse and (min_price is not None or max_price is not None):
        return filtered

    return sorter(filtered, key=_SORT_KEYS[sort_by], reverse=reverse)
