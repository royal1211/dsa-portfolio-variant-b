"""Rekursiya və sadə çeşidləmə alqoritmləri (AI ilə hazırlanmış tədris modulu)."""


def factorial(n):
    # Verilmiş n ədədinin faktorialını rekursiv hesablayır; vaxt O(n), yaddaş O(n).
    if n < 0:
        raise ValueError("Mənfi ədədin faktorialı olmur.")
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    # n-ci Fibonacci ədədini rekursiv tapır; vaxt O(2^n), yaddaş O(n).
    if n < 0:
        raise ValueError("İndeks mənfi ola bilməz.")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def recursive_sum(arr):
    # Siyahının elementlərinin cəmini rekursiv hesablayır; vaxt O(n), yaddaş O(n).
    if not arr:
        return 0
    return arr[0] + recursive_sum(arr[1:])


def selection_sort(arr):
    # Hər addımda ən kiçik elementi seçib önə gətirərək sıralayır; vaxt O(n^2), yaddaş O(1) əlavə.
    res = list(arr)
    n = len(res)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if res[j] < res[min_idx]:
                min_idx = j
        res[i], res[min_idx] = res[min_idx], res[i]
    return res


def merge_sort(arr):
    # Massivi yarıya bölüb rekursiv sıralayır və birləşdirir; vaxt O(n log n), yaddaş O(n).
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    print("Faktorial(5):", factorial(5))
    print("Fibonacci(7):", fibonacci(7))
    print("Rekursiv cəm([3, 5, 2, 8]):", recursive_sum([3, 5, 2, 8]))
    nums = [64, 25, 12, 22, 11]
    print("Selection Sort:", selection_sort(nums))
    print("Merge Sort:", merge_sort(nums))
