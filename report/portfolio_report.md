# Fərdi Tətbiqi Portfolio və Mini-Case Hesabatı (Variant B)
**Mövzu:** E-Ticarət Platformasında Məhsul Axtarışı və Çeşidləmə Mühərriki

---

## 1. Problem Analizi

### 1.1 Biznes və Texniki Kontekst
Müasir e-ticarət platformalarında istifadəçilər minlərlə məhsul arasında qiymət aralığına (`[min_price, max_price]`), kateqoriyaya və minimum reytinqə görə sürətli filtrasiya, həmçinin nəticələrin qiymət, reytinq, satış sayı və ya ada görə çeşidlənməsini tələb edir.

### 1.2 Məlumat Modeli və Məhdudiyyətlər
- Hər bir məhsul `Product` (`part2_ecommerce_engine/src/models.py`) strukturu ilə təmsil olunur: `product_id`, `name`, `category`, `price`, `rating`, `stock`, `sales_count`.
- Məhdudiyyət: Python-un daxili `sorted()`, `.sort()`, `heapq` və `bisect` kitabxanalarından istifadə qadağandır. Bütün çeşidləmə (`insertion_sort`, `merge_sort`, `quick_sort`) və ikili aralıq axtarışı (`lower_bound_price`, `upper_bound_price`, `binary_range_search`) sıfırdan yazılmışdır.
- Sabitlik (Stability) tələbi: Eyni qiymətə malik məhsullar çeşidlənərkən ilkin kataloq sırası (`insertion_sort` və `merge_sort` üçün) qorunmalıdır.

### 1.3 Layihə Strukturu
- `part1_portfolio/`: Xətti strukturlar (`01_linear`), Çeşidləmə və rekursiya (`02_sorting_recursion`), Axtarış və heşləmə (`03_search_hashing`), Qeyri-xətti strukturlar — BST və Qraf (`04_nonlinear_bst_graph`) üzrə README və skeletlər.
- `part2_ecommerce_engine/src/`: `models.py`, `sorters.py`, `search.py`, `benchmark.py`.
- `part2_ecommerce_engine/tests/test_engine.py`: 9 avtomatlaşdırılmış test (6+ edge case, stability, inteqrasiya və AST yoxlaması).
- `part2_ecommerce_engine/results/`: `benchmark_results.csv` və `sorting_benchmark.png`.

---

## 2. Mənbə Kodu

Mühərrikin əsas komponentləri aşağıdakı modullarda yerləşir:

- **Məlumat Modeli:** [`models.py`](../part2_ecommerce_engine/src/models.py) — `Product` dataclass və giriş validasiyası (`price >= 0`, `0 <= rating <= 5`, `stock >= 0`, `sales_count >= 0`).
- **Çeşidləmə Mühərriki:** [`sorters.py`](../part2_ecommerce_engine/src/sorters.py)
  - `insertion_sort`: Sabit (stable), yerində sürüşdürmə məntiqi ilə yeni siyahı qaytarır; artan (sıralı) girişlərdə $O(n)$ işləyir.
  - `merge_sort`: Sabit (stable), Divide & Conquer yanaşması ilə bütün hallarda zəmanətli $O(n \log n)$ vaxt və $O(n)$ yaddaş.
  - `quick_sort`: Median-of-three pivot seçimi, 3-lü bölmə (3-way partition) və kiçik hissəyə rekursiya + böyük hissədə iterasiya ilə stek dərinliyini $O(\log n)$-də saxlayır (təkrarlanan qiymətlərdə və sıralı girişlərdə $O(n^2)$ pisləşməsinin qarşısını alır).
- **Axtarış və Filtrləmə Mühərriki:** [`search.py`](../part2_ecommerce_engine/src/search.py)
  - `lower_bound_price` və `upper_bound_price`: $O(\log n)$ vaxtda `[min_price, max_price]` aralığının başlanğıc və son indekslərini tapır.
  - `binary_range_search`: $O(\log n + k)$ vaxtda aralıqdakı $k$ məhsulu qaytarır.
  - `query_products`: Qiymət aralığı axtarışını, kateqoriya/reytinq filtrini və seçilmiş alqoritmlə çeşidləməni birləşdirir.
- **Benchmark Skripti:** [`benchmark.py`](../part2_ecommerce_engine/src/benchmark.py) — `time.perf_counter()` ilə təsadüfi, artan və azalan girişlərdə ölçmə aparır.

---

## 3. Test Halları

Testlər `pytest` vasitəsilə [`test_engine.py`](../part2_ecommerce_engine/tests/test_engine.py) faylında icra edilmişdir (`9 passed in 0.06s`):

| # | Test Adı | Yoxlanılan Ssenari | Nəticə |
| :- | :--- | :--- | :---: |
| 1 | `test_edge_case_empty_list` | Boş siyahı (`[]`) çeşidləmə və axtarışda | PASSED |
| 2 | `test_edge_case_single_element` | Tək elementli siyahı və sərhəd axtarışı | PASSED |
| 3 | `test_edge_case_already_sorted_and_reverse_sorted` | Artıq artan, tam azalan və `reverse=True` | PASSED |
| 4 | `test_edge_case_all_duplicate_prices` | Bütün məhsulların qiyməti eyni olduqda | PASSED |
| 5 | `test_edge_case_binary_range_boundaries_and_invalid_range` | Sərhəd uyğunluğu, kənar aralıq və `min_price > max_price` | PASSED |
| 6 | `test_edge_case_invalid_product_validation` | Mənfi qiymət, səhv reytinq (`5.5`), mənfi stok (`ValueError`) | PASSED |
| 7 | `test_stability_insertion_and_merge_sort` | Eyni qiymətli elementlərdə `insertion_sort` və `merge_sort` sabitliyi | PASSED |
| 8 | `test_query_products_integration` | Aralıq axtarışı + kateqoriya/reytinq filtri + `quick_sort` | PASSED |
| 9 | `test_no_builtin_sort_or_bisect_used` | AST analizi ilə `sorted`, `.sort`, `heapq`, `bisect` qadağasının yoxlanması | PASSED |

---

## 4. Nəzəri və Empirik Analiz

### 4.1 Nəzəri Mürəkkəblik Müqayisəsi

| Alqoritm | Ən Yaxşı Vaxt | Orta Vaxt | Ən Pis Vaxt | Əlavə Yaddaş | Sabitlik |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `insertion_sort` | $O(n)$ | $O(n^2)$ | $O(n^2)$ | $O(n)$ (çıxış) / $O(1)$ (işçi) | Bəli |
| `merge_sort` | $O(n \log n)$ | $O(n \log n)$ | $O(n \log n)$ | $O(n)$ | Bəli |
| `quick_sort` | $O(n \log n)$ | $O(n \log n)$ | $O(n^2)$ (nadir) | $O(\log n)$ (stek) | Xeyr |
| `binary_range_search` | $O(\log n)$ | $O(\log n + k)$ | $O(\log n + k)$ | $O(k)$ (nəticə) | — |

### 4.2 Empirik Ölçmə Nəticələri (`time.perf_counter`, median 3 təkrar, ms)

Tam verilənlər [`benchmark_results.csv`](../part2_ecommerce_engine/results/benchmark_results.csv) faylında saxlanılmışdır. Seçilmiş ölçülər üzrə nəticələr:

| Paylanma | $n$ | `insertion_sort` (ms) | `merge_sort` (ms) | `quick_sort` (ms) |
| :--- | :---: | :---: | :---: | :---: |
| **Random** | 100 | 0.2479 | 0.2175 | 0.1665 |
| **Random** | 1000 | 27.6027 | 1.7914 | 1.6340 |
| **Random** | 2000 | 120.0427 | 3.8494 | 3.6287 |
| **Ascending** | 100 | 0.0162 | 0.1083 | 0.1208 |
| **Ascending** | 1000 | 0.1763 | 1.5308 | 3.2662 |
| **Ascending** | 2000 | 0.3638 | 3.1196 | 8.3442 |
| **Descending** | 100 | 0.5061 | 0.1084 | 0.1197 |
| **Descending** | 1000 | 56.4107 | 1.4676 | 2.6942 |
| **Descending** | 2000 | 261.5644 | 3.5832 | 8.3588 |

![Empirik Çeşidləmə Qrafiki](../part2_ecommerce_engine/results/sorting_benchmark.png)

### 4.3 Müşahidə və Şərh
1. **Təsadüfi (Random) giriş:** $n=2000$ olduqda `insertion_sort` ($120.04\text{ ms}$) kvadratik böyümə ($O(n^2)$) səbəbindən `merge_sort` ($3.85\text{ ms}$) və `quick_sort`-dan ($3.63\text{ ms}$) ~31–33 dəfə yavaşdır.
2. **Artan (Ascending) giriş:** `insertion_sort` $O(n)$ davranış göstərərək $n=2000$-də cəmi $0.36\text{ ms}$ nəticə ilə bütün alqoritmlərdən sürətli olur.
3. **Azalan (Descending) giriş:** `insertion_sort` ən pis hala ($O(n^2)$) düşərək $261.56\text{ ms}$-ə çatır. `merge_sort` ($3.58\text{ ms}$) və median-of-three pivotlu `quick_sort` ($8.36\text{ ms}$) isə $O(n \log n)$ dayanıqlığını qoruyur.

---

## 5. Texniki Refleksiya və AI Şəffaflıq Bəyanatı

### 5.1 Texniki Refleksiya
- **Ən vacib dizayn qərarı:** `quick_sort`-da sadə son-element pivotu əvəzinə **median-of-three** və **3-lü bölmə (3-way partition)** tətbiqi Python-un `RecursionError` (limit ~1000) riskini aradan qaldırdı və sıralı/təkrarlanan verilənlərdə $O(n \log n)$ performansını qorudu.
- **Sabitlik və Praktiki Seçim:** E-ticarət kataloqunda eyni qiymətli məhsulların mövcud sırasını qorumaq üçün əsas mühərrikdə defolt olaraq `merge_sort` seçilmişdir. Kiçik və ya demək olar ki, sıralı siyahılar üçün `insertion_sort` optimaldır.
- **Gələcək Təkmilləşdirmə:** Böyük ölçülü kataloqlarda (`n > 100_000`) `merge_sort` daxilində kiçik alt-massivlər (`len <= 32`) üçün `insertion_sort`-a keçid (Timsort-a bənzər hibrid yanaşma) sabit amili daha da azalda bilər.

### 5.2 AI Şəffaflıq Bəyanatı
Bu layihənin qovluq strukturunun qurulması, Part 1 skeletlərinin, Part 2 çeşidləmə/axtarış modullarının, unit testlərin, benchmark skriptinin və hesabatın hazırlanmasında AI kodlaşdırma köməkçisindən istifadə olunmuşdur. Bütün alqoritmik məntiq (sıfırdan `insertion_sort`, `merge_sort`, `quick_sort` və `binary_range_search`), testlər (`pytest` — 9/9 keçid) və `time.perf_counter` empirik ölçmələri yerli mühitdə icra edilərək nəticələri birbaşa yoxlanılmışdır.
