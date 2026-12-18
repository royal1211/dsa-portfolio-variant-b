# 02. Çeşidləmə və Rekursiya (Sorting & Recursion)

Bu modul rekursiv yanaşmaların (Divide & Conquer) və klassik çeşidləmə alqoritmlərinin müqayisəli skeletini təqdim edir. Part 2-dəki e-ticarət mühərrikində (`sorters.py`) istifadə olunan `insertion_sort`, `merge_sort` və `quick_sort` alqoritmlərinin nəzəri əsasları burada cəmlənib.

## Alqoritmlərin Xüsusiyyətləri

| Alqoritm | Ən yaxşı | Orta | Ən pis | Yaddaş | Sabitlik (Stable) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Insertion Sort | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(1)$ | Bəli |
| Merge Sort | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Bəli |
| Quick Sort (Randomized/Hoare-Lomuto) | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ | $O(\log n)$ | Xeyr |

## Fayllar
- `sorting_recursion.py`: Rekursiya nümunələri və çeşidləmə interfeysləri.
