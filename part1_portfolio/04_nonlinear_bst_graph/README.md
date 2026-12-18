# 04. Qeyri-Xətti Strukturlar: BST və Qraflar (Non-Linear: BST & Graphs)

Bu modul İkili Axtarış Ağacı (Binary Search Tree - BST) və Qraf (Adjacency List, BFS/DFS) strukturlarının əsas skeletlərini təqdim edir.

## Mürəkkəblik Xülasəsi

| Struktur / Alqoritm | Orta Vaxt | Ən Pis Vaxt | Yaddaş |
| :--- | :---: | :---: | :---: |
| BST (Axtarış / Əlavə etmə) | $O(\log n)$ | $O(n)$ (balanssız) | $O(n)$ |
| Qraf BFS (Eninə keçid) | $O(V + E)$ | $O(V + E)$ | $O(V)$ |
| Qraf DFS (Dərinə keçid) | $O(V + E)$ | $O(V + E)$ | $O(V)$ |

## Fayllar
- `bst_graph.py`: `BSTNode`, `BinarySearchTree` və `Graph` (BFS/DFS) skeletləri.
