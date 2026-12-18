# 01. Xətti Məlumat Strukturları (Linear Data Structures)

Bu modul DSA portfoliosunun birinci hissəsi olaraq əsas xətti strukturların (Massiv/Siyahı, Bağlı Siyahı, Stack və Queue) nəzəri əsaslarını və skelet implementasiyalarını əhatə edir.

## Mürəkkəblik Xülasəsi

| Struktur | Axtarış (Search) | Əlavə etmə (Insert) | Silmə (Delete) | Yaddaş |
| :--- | :---: | :---: | :---: | :---: |
| Dinamik Massiv | $O(n)$ | $O(1)$ amortizasiyalı (sona) | $O(n)$ | $O(n)$ |
| Tək Bağlı Siyahı | $O(n)$ | $O(1)$ (başa) | $O(1)$ (əvvəlki bəlli olduqda) | $O(n)$ |
| Stack (LIFO) | $O(n)$ | $O(1)$ (`push`) | $O(1)$ (`pop`) | $O(n)$ |
| Queue (FIFO) | $O(n)$ | $O(1)$ (`enqueue`) | $O(1)$ (`dequeue`) | $O(n)$ |

## Fayllar
- `linear_structures.py`: `Node`, `SinglyLinkedList`, `Stack` və `Queue` siniflərinin skeleti.
