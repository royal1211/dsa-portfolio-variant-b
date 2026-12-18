# 03. Axtarış və Heşləmə (Searching & Hashing)

Bu modul xətti axtarış, ikili axtarış (Binary Search), aralıq axtarışı (Binary Range Search) və heş cədvəllərinin (Hash Table) əsaslarını əhatə edir.

## Mürəkkəblik Xülasəsi

| Metod | Orta Vaxt | Ən Pis Vaxt | İlkin Şərt |
| :--- | :---: | :---: | :--- |
| Xətti Axtarış | $O(n)$ | $O(n)$ | Yoxdur |
| İkili Axtarış (Binary Search) | $O(\log n)$ | $O(\log n)$ | Sıralanmış massiv |
| Aralıq Axtarışı (`lower_bound` / `upper_bound`) | $O(\log n + k)$ | $O(\log n + k)$ | Sıralanmış massiv ($k$ = nəticə sayı) |
| Heş Cədvəli (Chaining / Open Addressing) | $O(1)$ | $O(n)$ | Yaxşı heş funksiyası |

## Fayllar
- `search_hashing.py`: `HashTable` (Separate Chaining) və ikili axtarış skeleti.
