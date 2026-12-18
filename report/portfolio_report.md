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
- `part1_portfolio/`: Xətti strukturlar (`01_linear`), Çeşidləmə və rekursiya (`02_sorting_recursion`), Axtarış və heşləmə (`03_search_hashing`), Qeyri-xətti strukturlar — BST və Qraf (`04_nonlinear_bst_graph`) üzrə README və işlək kodlar.
- `part2_ecommerce_engine/src/`: `models.py`, `sorters.py`, `search.py`, `benchmark.py`.
- `part2_ecommerce_engine/tests/test_engine.py`: 9 avtomatlaşdırılmış test (6+ edge case, stability, inteqrasiya və AST yoxlaması).
- `part2_ecommerce_engine/results/`: `benchmark_results.csv`, `range_search_results.csv` və `sorting_benchmark.png`.

### 1.4 Vaxt–Yaddaş Kompromisi (Time–Space Trade-off)
E-ticarət mühərrikində alqoritm seçimi vaxt və yaddaş sərfiyyatı arasındakı balansdan asılıdır:
- **`insertion_sort` ($O(1)$ əlavə işçi yaddaş):** Yaddaşa ən qənaətcil yanaşmadır (yalnız çıxış siyahısı üçün $O(n)$). Sıralı və ya demək olar ki, sıralı kiçik kataloqlarda $O(n)$ vaxtda işləyir, lakin böyük təsadüfi/azalan girişlərdə $O(n^2)$ vaxt itkisi yaradır.
- **`merge_sort` ($O(n)$ əlavə yaddaş):** Birləşdirmə mərhələsi üçün əlavə $O(n)$ yaddaş tələb etsə də, bütün giriş paylanmalarında zəmanətli $O(n \log n)$ vaxt və **sabitlik (stability)** verir.
- **`quick_sort` ($O(\log n)$ stek yaddaşı):** Median-of-three pivot və 3-lü bölmə ilə kiçik alt-massivə rekursiya edib böyüyünü iterasiya ilə davam etdirdiyi üçün stek dərinliyi $O(\log n)$ ilə məhdudlaşır; yaddaşı `merge_sort`-dan azdır, lakin **sabit deyil**.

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

### 4.1 Nəzəri Mürəkkəblik Müqayisəsi ($O$, $\Omega$, $\Theta$)

| Alqoritm | Ən Yaxşı ($\Omega$) | Orta ($\Theta$) | Ən Pis ($O$) | Əlavə Yaddaş | Sabitlik |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `insertion_sort` | $\Omega(n)$ | $\Theta(n^2)$ | $O(n^2)$ | $O(1)$ (işçi) / $O(n)$ (çıxış) | Bəli |
| `merge_sort` | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n \log n)$ | $O(n)$ | Bəli |
| `quick_sort` | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n^2)$ (nadir) | $O(\log n)$ (stek) | Xeyr |
| `binary_range_search` | $\Omega(\log n)$ | $\Theta(\log n + k)$ | $O(\log n + k)$ | $O(k)$ (nəticə) | — |

### 4.2 Empirik Ölçmə Nəticələri (`time.perf_counter`)

Tam verilənlər [`benchmark_results.csv`](../part2_ecommerce_engine/results/benchmark_results.csv) (3 təkrarın medianı, ms) və [`range_search_results.csv`](../part2_ecommerce_engine/results/range_search_results.csv) (50 təkrarın medianı, $\mu\text{s}$) fayllarında saxlanılmışdır:

| Paylanma | $n$ | `insertion_sort` (ms) | `merge_sort` (ms) | `quick_sort` (ms) | `binary_range_search` ($\mu\text{s}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random** | 100 | 0.3634 | 0.2098 | 0.1573 | — |
| **Random** | 1000 | 40.5811 | 2.2649 | 2.2616 | — |
| **Random** | 2000 | 162.6467 | 5.1066 | 5.0194 | — |
| **Ascending** | 100 | 0.0220 | 0.1365 | 0.1713 | 1.5 |
| **Ascending** | 1000 | 0.2202 | 1.7333 | 4.4994 | 3.1 |
| **Ascending** | 2000 | 0.5009 | 4.0778 | 11.6558 | 3.7 |
| **Descending** | 100 | 0.7052 | 0.1468 | 0.1437 | — |
| **Descending** | 1000 | 74.7898 | 1.9714 | 3.6434 | — |
| **Descending** | 2000 | 314.9734 | 5.3738 | 9.3985 | — |

![Empirik Çeşidləmə Qrafiki](../part2_ecommerce_engine/results/sorting_benchmark.png)

### 4.3 Müşahidə və Şərh
1. **Təsadüfi (Random) giriş:** $n=2000$ olduqda `insertion_sort` ($162.65\text{ ms}$) kvadratik böyümə ($O(n^2)$) səbəbindən `merge_sort` ($5.11\text{ ms}$) və `quick_sort`-dan ($5.02\text{ ms}$) ~32 dəfə yavaşdır.
2. **Artan (Ascending) giriş:** `insertion_sort` $\Omega(n)$ davranış göstərərək $n=2000$-də cəmi $0.50\text{ ms}$ nəticə ilə bütün alqoritmlərdən sürətli olur.
3. **Azalan (Descending) giriş:** `insertion_sort` ən pis hala ($O(n^2)$) düşərək $314.97\text{ ms}$-ə çatır. `merge_sort` ($5.37\text{ ms}$) və median-of-three pivotlu `quick_sort` ($9.40\text{ ms}$) isə $\Theta(n \log n)$ dayanıqlığını qoruyur.
4. **İkili Aralıq Axtarışı:** `binary_range_search` $n=100$-dən $n=2000$-ə (20x artım) yüksəldikdə cəmi $1.5\ \mu\text{s}$-dən $3.7\ \mu\text{s}$-ə qədər böyüyərək loqarifmik $O(\log n + k)$ davranışını təsdiqləyir.

---

## 5. Texniki Refleksiya və AI Şəffaflıq Bəyanatı

### 5.1 Texniki Refleksiya və Miqyaslanma ($N > 10^7$)
- **Ən vacib dizayn qərarı:** `quick_sort`-da sadə son-element pivotu əvəzinə **median-of-three** və **3-lü bölmə (3-way partition)** tətbiqi Python-un `RecursionError` (limit ~1000) riskini aradan qaldırdı və sıralı/təkrarlanan verilənlərdə $\Theta(n \log n)$ performansını qorudu.
- **Sabitlik və Praktiki Seçim:** E-ticarət kataloqunda eyni qiymətli məhsulların mövcud sırasını qorumaq üçün əsas mühərrikdə defolt olaraq `merge_sort` seçilmişdir. Kiçik və ya demək olar ki, sıralı siyahılar üçün `insertion_sort` optimaldır.
- **$N > 10^7$ Miqyaslanma Analizi:** Məhsul sayı $10^7$-dən çox olduqda tək maşının RAM yaddaşında Python obyektlərini (`Product` + `merge_sort`-un $O(n)$ əlavə siyahısı) saxlamaq və çeşidləmək RAM limitini aşır (OOM riski) və GC gecikmələri yaradır. Real istehsal mühitində bu problem aşağıdakı kimi həll olunur:
  1. **External Merge Sort:** Verilənlər RAM-a sığan bloklara bölünüb diskdə çeşidlənir və $k$-yollu birləşdirmə (k-way merge) ilə birləşdirilir.
  2. **B-Tree / Verilənlər Bazası İndeksləməsi:** `price` və `(category, price)` üzərində B-Tree / B+Tree indeksləri quraraq aralıq sorğularını ($O(\log N + k)$) yaddaşa tam yükləmədən diskdən/keşdən icra etmək.
  3. **Paylanmış Emal (Distributed Processing):** Kataloqu qiymət və ya kateqoriya üzrə shard-lara bölərək paralel/paylanmış mühitdə (məsələn, Spark/Elasticsearch) çeşidləmək və axtarış aparmaq.

### 5.2 AI Şəffaflıq Bəyanatı
Bu layihənin hazırlanmasında **Antigravity** AI köməkçisindən aşağıdakı konkret mərhələlərdə istifadə edilmişdir:
1. **Qovluq qurma və kod skeleti:** `part1_portfolio/` (4 mövzu) və `part2_ecommerce_engine/` strukturunun yaradılması, `Product` modeli və sıfırdan `insertion_sort`, `merge_sort`, `quick_sort`, `binary_range_search` funksiyalarının yazılması.
2. **Test və yoxlama:** `test_engine.py` daxilində 9 unit testin (edge cases, stability, AST yoxlaması) hazırlanması və `pytest` ilə icrası.
3. **Benchmark və vizuallaşdırma:** `benchmark.py` skriptinin yazılması, `time.perf_counter` ölçmələrinin aparılması, CSV və `matplotlib` PNG qrafikinin generasiyası.
4. **Audit və hesabat:** Layihənin 10 ballıq rubrika üzrə auditi (`.gitignore`, `dfs`, `O/Ω/Θ`, `$N > 10^7$` çatışmazlıqlarının aşkarlanması) və `report/portfolio_report.md` hesabatının təkmilləşdirilməsi.

**İstifadə olunan əsas promptlar:**
- *"Bu qovluqda 'Fərdi Tətbiqi Portfolio və Mini-Case Tapşırığı (10 bal)' üzrə Variant B ('E-Ticarət Platformasında Məhsul Axtarışı və Çeşidləmə Mühərriki') layihəsini qur..."*
- *"Bu layihənin tam yoxlama xülasəsini (summary) çıxar..."*
- *"Bu repozitoriyanı (dsa-portfolio-variant-b) tapşırıq və 10 ballıq rubrikaya görə ciddi audit et..."*
- *"Audit hesabatında tapılan bütün 6 çatışmazlığı aradan qaldır və testləri yenidən işlət..."*

Bütün alqoritmlər, testlər (`pytest` — 9/9 keçid) və empirik ölçmələr yerli mühitdə icra edilərək nəticələri birbaşa yoxlanılmışdır.
