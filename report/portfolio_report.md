# Fərdi Tətbiqi Portfolio və Mini-Case Hesabatı (Variant B)
**Mövzu:** E-Ticarət Platformasında Məhsul Axtarışı və Çeşidləmə Mühərriki

---

## 1. Problem Analizi

### 1.1 Biznes və Texniki Kontekst
Müasir e-ticarət platformalarında istifadəçilər minlərlə məhsul arasında qiymət aralığına (`[min_price, max_price]`), kateqoriyaya və minimum reytinqə görə sürətli filtrasiya, həmçinin nəticələrin qiymət, reytinq, satış sayı və ya ada görə çeşidlənməsini tələb edir.

### 1.2 Məlumat Modeli və Məhdudiyyətlər
- Hər bir məhsul `Product` ([models.py](../part2_ecommerce_engine/models.py)) strukturu ilə təmsil olunur: `product_id`, `name`, `category`, `price`, `rating`, `stock`, `sales_count`.
- Məhdudiyyət: Python-un daxili `sorted()`, `.sort()`, `heapq` və `bisect` kitabxanalarından istifadə qadağandır. Bütün çeşidləmə (`insertion_sort`, `merge_sort`, `quick_sort`) və ikili aralıq axtarışı (`lower_bound_price`, `upper_bound_price`, `binary_range_search`) sıfırdan yazılmışdır.
- Sabitlik (Stability) tələbi: Məhsullar qiymətə görə çeşidlənərkən eyni qiymətli məhsulların əvvəlki reytinq sırası pozulmamalıdır. Empirik sabitlik ölçməsi ([stability_results.csv](../part2_ecommerce_engine/results/stability_results.csv)) göstərir ki, $n=2000$ olduqda `insertion_sort` və `merge_sort` bütün ssenarilərdə `0` pozuntu ilə sabit qalır, `quick_sort` isə `6100`–`13743` sıra pozuntusu yaradır. Bu səbəbdən e-ticarət mühərrikində (`query_products`) defolt çeşidləyici kimi `merge_sort` seçilmişdir.

### 1.3 Layihə Strukturu
- `part1_portfolio/`:
  - `01_linear/`: Tələbənin öz laboratoriya işləri — `lab1_linked_list_csharp/` (C#, 9 tapşırıq), `lab2_playlist_history_queue_csharp/` (C#, pleylist, tarixçə, növbə) və `lab3_queues_python/` (Python, `collections.deque` növbələri).
  - `03_search_hashing/`: Tələbənin öz laboratoriya işi — `lab4_hash_tables_python/` (Python, Separate Chaining + MAD, Open Addressing, kolliziya analizi).
  - `02_sorting_recursion/` və `04_nonlinear_bst_graph/`: Bu mövzular üzrə laboratoriya işi olmadığı üçün AI (Antigravity) ilə hazırlanmış sadə Python modulları (`sorting_recursion.py` və `bst_graph.py`).
- `part2_ecommerce_engine/`: `models.py`, `sorters.py`, `search.py`, `benchmark.py` və `test_engine.py` (13 avtomatlaşdırılmış test: edge case-lər, mənfi/sıfır dəyərlər, sabitlik, Quick Sort qeyri-sabitlik nümunəsi, inteqrasiya və AST yoxlaması).
- `part2_ecommerce_engine/results/`: `benchmark_results.csv`, `range_search_results.csv`, `stability_results.csv`, `sorting_benchmark.png` və `stability_benchmark.png`.

### 1.4 Vaxt–Yaddaş Kompromisi (Time–Space Trade-off)
- **`insertion_sort` ($O(1)$ əlavə işçi yaddaş):** Yaddaşa ən qənaətcil yanaşmadır (yalnız çıxış siyahısı üçün $O(n)$). Artıq sıralı girişlərdə $\Omega(n)$ vaxtda işləyir, lakin böyük təsadüfi/azalan girişlərdə $O(n^2)$ vaxt itkisi yaradır.
- **`merge_sort` ($O(n)$ əlavə yaddaş):** Birləşdirmə mərhələsi üçün əlavə $O(n)$ yaddaş tələb etsə də, bütün giriş paylanmalarında zəmanətli $\Theta(n \log n)$ vaxt və **tam sabitlik (0 pozuntu)** verir.
- **`quick_sort` ($O(\log n)$ stek yaddaşı):** Median-of-three pivot və 3-lü bölmə ilə kiçik alt-massivə rekursiya edib böyüyünü iterasiya ilə davam etdirdiyi üçün stek dərinliyi $O(\log n)$ ilə məhdudlaşır; yaddaşı `merge_sort`-dan azdır, lakin **sabit deyil**.

---

## 2. Mənbə Kodu və Sənədləşdirmə

- **Məlumat Modeli:** [models.py](../part2_ecommerce_engine/models.py) — `Product` dataclass və giriş validasiyası (`price >= 0`, `0 <= rating <= 5`, `stock >= 0`, `sales_count >= 0`).
- **Çeşidləmə Mühərriki:** [sorters.py](../part2_ecommerce_engine/sorters.py)
  - `insertion_sort`: Ciddi (`<`/`>`) müqayisə ilə sabit çeşidləmə.
  - `merge_sort`: Birləşdirmədə bərabər açarlar üçün sol elementə üstünlük verən sabit Divide & Conquer çeşidləmə.
  - `quick_sort`: Median-of-three pivot, 3-way partition və $O(\log n)$ stek dərinliyi (qeyri-sabit).
- **Axtarış və Filtrləmə Mühərriki:** [search.py](../part2_ecommerce_engine/search.py)
  - `lower_bound_price` (ilk `>=`) və `upper_bound_price` (ilk `>`): $O(\log n)$ sərhəd axtarışı.
  - `binary_range_search`: `[start:end]` dilimi ilə $O(\log n + k)$ aralıq axtarışı.
  - `query_products`: Qiymət aralığı, kateqoriya, reytinq filtrləri və seçilmiş alqoritmlə çeşidləmə.
- **Benchmark və Sabitlik Ölçməsi:** [benchmark.py](../part2_ecommerce_engine/benchmark.py) — `time.perf_counter()` ilə vaxt (5 təkrar medianı) və `measure_stability()` ilə sabitlik pozuntusu ölçməsi.

---

## 3. Test Halları

Testlər `pytest` vasitəsilə [test_engine.py](../part2_ecommerce_engine/test_engine.py) faylında icra edilmişdir (`13 passed in 0.11s`):

| # | Test Adı | Yoxlanılan Ssenari | Nəticə |
| :- | :--- | :--- | :---: |
| 1 | `test_edge_case_empty_list` | Boş siyahı (`[]`) çeşidləmə və axtarışda | PASSED |
| 2 | `test_edge_case_single_element` | Tək elementli siyahı və sərhəd axtarışı | PASSED |
| 3 | `test_edge_case_already_sorted_and_reverse_sorted` | Artıq artan, tam azalan və `reverse=True` | PASSED |
| 4 | `test_edge_case_all_duplicate_prices` | Bütün məhsulların qiyməti eyni olduqda | PASSED |
| 5 | `test_edge_case_binary_range_boundaries_and_invalid_range` | Sərhəd uyğunluğu, kənar aralıq və `min_price > max_price` | PASSED |
| 6 | `test_edge_case_invalid_product_validation` | Mənfi qiymət, səhv reytinq (`5.5`), mənfi stok (`ValueError`) | PASSED |
| 7 | `test_edge_case_zero_price_products` | Sıfır qiymətli (`0.0`) məhsulların 3 alqoritmlə sıralanması | PASSED |
| 8 | `test_generic_key_with_negative_and_zero_numbers` | `[-3, 0, -1, 5, 0]` üzərində ümumi `key` ilə sıralama | PASSED |
| 9 | `test_stability_insertion_and_merge_sort` | Eyni qiymətli elementlərdə `insertion_sort` və `merge_sort` sabitliyi | PASSED |
| 10 | `test_stability_large_duplicate_dataset` | `n=500` təkrarlanan qiymətli datada 3 ssenaridə 0 pozuntu | PASSED |
| 11 | `test_quick_sort_instability_demonstration` | 7 elementli deterministik nümunədə Quick Sort qeyri-sabitliyi | PASSED |
| 12 | `test_query_products_integration` | Aralıq axtarışı + kateqoriya/reytinq filtri + `quick_sort` | PASSED |
| 13 | `test_no_builtin_sort_or_bisect_used` | Part II modullarında `sorted`/`.sort`/`heapq`/`bisect` qadağası (AST) | PASSED |

---

## 4. Nəzəri və Empirik Analiz

### 4.1 Nəzəri Mürəkkəblik Müqayisəsi ($O$, $\Omega$, $\Theta$)

| Alqoritm | Ən Yaxşı ($\Omega$) | Orta ($\Theta$) | Ən Pis ($O$) | Əlavə Yaddaş | Sabitlik |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `insertion_sort` | $\Omega(n)$ | $\Theta(n^2)$ | $O(n^2)$ | $O(1)$ (işçi) / $O(n)$ (çıxış) | Bəli |
| `merge_sort` | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n \log n)$ | $O(n)$ | Bəli |
| `quick_sort` | $\Omega(n \log n)$ | $\Theta(n \log n)$ | $O(n^2)$ (nadir) | $O(\log n)$ (stek) | Xeyr |
| `binary_range_search` | $\Omega(\log n)$ | $\Theta(\log n + k)$ | $O(\log n + k)$ | $O(k)$ (nəticə) | — |

### 4.2 Empirik Vaxt Ölçmələri (`time.perf_counter`, 5 təkrarın medianı)

Tam verilənlər [benchmark_results.csv](../part2_ecommerce_engine/results/benchmark_results.csv) (ms) və [range_search_results.csv](../part2_ecommerce_engine/results/range_search_results.csv) ($\mu\text{s}$, 50 təkrar) fayllarındadır:

| Paylanma | $n$ | `insertion_sort` (ms) | `merge_sort` (ms) | `quick_sort` (ms) | `binary_range_search` ($\mu\text{s}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Random** | 100 | 0.2435 | 0.1254 | 0.1121 | — |
| **Random** | 500 | 6.6126 | 0.7705 | 0.7054 | — |
| **Random** | 1000 | 26.5423 | 1.6613 | 1.6250 | — |
| **Random** | 2000 | 114.2448 | 3.7066 | 3.6630 | — |
| **Random** | 5000 | 760.7425 | 11.2770 | 10.3073 | — |
| **Random** | 10000 | 3043.0870 | 24.9093 | 23.2114 | — |
| **Ascending** | 100 | 0.0161 | 0.1049 | 0.1224 | 1.2 |
| **Ascending** | 500 | 0.0822 | 0.6249 | 1.1406 | 2.2 |
| **Ascending** | 1000 | 0.1682 | 1.3330 | 3.1304 | 2.4 |
| **Ascending** | 2000 | 0.3502 | 2.8747 | 8.4079 | 2.7 |
| **Ascending** | 5000 | 0.8451 | 8.4953 | 31.6579 | 2.8 |
| **Ascending** | 10000 | 1.7112 | 18.3402 | 87.1342 | 3.0 |
| **Descending** | 100 | 0.4948 | 0.1092 | 0.1084 | — |
| **Descending** | 500 | 12.7594 | 0.6344 | 0.9734 | — |
| **Descending** | 1000 | 53.4349 | 1.3605 | 2.4802 | — |
| **Descending** | 2000 | 219.6152 | 2.8785 | 6.4805 | — |
| **Descending** | 5000 | 1424.9385 | 8.4322 | 23.7884 | — |
| **Descending** | 10000 | 5649.8927 | 18.1454 | 65.0078 | — |

![Empirik Çeşidləmə Qrafiki](../part2_ecommerce_engine/results/sorting_benchmark.png)

### 4.3 Empirik Sabitlik Ölçmələri (`n = 2000` və Deterministik Nümunə)

Tam verilənlər [stability_results.csv](../part2_ecommerce_engine/results/stability_results.csv) faylındadır (`n = 100, 500, 1000, 2000`):

| Ssenari | $n$ | `insertion_sort` (Pozuntu / Status) | `merge_sort` (Pozuntu / Status) | `quick_sort` (Pozuntu / Status) |
| :--- | :---: | :---: | :---: | :---: |
| **Random** | 2000 | `0` / **SABİT** | `0` / **SABİT** | `9684` / **SABİT DEYİL** |
| **Ascending** | 2000 | `0` / **SABİT** | `0` / **SABİT** | `6100` / **SABİT DEYİL** |
| **Descending** | 2000 | `0` / **SABİT** | `0` / **SABİT** | `13743` / **SABİT DEYİL** |

![Empirik Sabitlik Qrafiki](../part2_ecommerce_engine/results/stability_benchmark.png)

**Deterministik Quick Sort Qeyri-Sabitlik Nümunəsi (7 element, reytinq `5.0 -> 4.4`):**
- Giriş (`(product_id, price)`): `[(1, 20.0), (2, 10.0), (3, 20.0), (4, 30.0), (5, 20.0), (6, 10.0), (7, 20.0)]`
- `insertion_sort` və `merge_sort`: `[(2, 10.0), (6, 10.0), (1, 20.0), (3, 20.0), (5, 20.0), (7, 20.0), (4, 30.0)]` (`20.0` üçün `[1, 3, 5, 7]` qorunur)
- `quick_sort`: `[(2, 10.0), (6, 10.0), (3, 20.0), (7, 20.0), (5, 20.0), (1, 20.0), (4, 30.0)]` (`20.0` üçün `[3, 7, 5, 1]` sırası pozulur)

### 4.4 Müşahidə və Şərh
- **(a) Insertion Sort-un $\Omega(n)$ vs $O(n^2)$ davranışı:** Artan girişdə daxili `while` dövrü heç vaxt geri sürüşdürmə etmir (yalnız 1 müqayisə), buna görə $n=10000$-də `1.71 ms` ($\Omega(n)$) işləyir. Azalan girişdə isə hər element əvvəlki bütün elementlərlə yer dəyişdirir ($n(n-1)/2$ əməliyyat) və $n=10000$-də `5649.89 ms`-ə ($O(n^2)$) çatır.
- **(b) Merge Sort-un sabit performansı:** Girişin ilkin sırasından asılı olmayaraq massivi həmişə yarıya bölür ($\log_2 n$ səviyyə) və hər səviyyədə $n$ müqayisə edir. Bu səbəbdən `random` (`24.91 ms`), `ascending` (`18.34 ms`) və `descending` (`18.15 ms`) girişlərdə $\Theta(n \log n)$ davranışını qoruyur.
- **(c) Median-of-three + 3-way partition-ın rolu:** Artıq sıralanmış girişlərdə son elementi pivot seçmək $O(n^2)$ çökməsi və Python-da `RecursionError` yaradardı. Median-of-three baş, orta və sonun medianını seçərək massivi balanslı bölür, kiçik hissəyə rekursiya isə stek dərinliyini $O(\log n)$-də saxlayır.
- **(d) Quick Sort-un qeyri-sabitliyi:** 3-way partition zamanı `lt`, `i` və `gt` göstəriciləri uzaq elementləri bir-biri ilə `swap` edir (yuxarıdakı 7 elementli nümunədə `id=1` sonlara, `id=3` əvvələ düşür), nəticədə eyni qiymətli məhsulların reytinq sırası pozulur.
- **(e) E-ticarət tövsiyəsi və yaddaş kompromisi:** Reytinq sırasının qorunması məcburi olduğu üçün defolt olaraq **`merge_sort`** tövsiyə olunur; bunun qiyməti $O(n)$ əlavə yaddaşdır, lakin müasir serverlərdə tipik kataloq səhifələri ($n \le 10^5$) üçün bu yaddaş tam məqbuldur.

---

## 5. Texniki Refleksiya və AI Şəffaflıq Bəyanatı

### 5.1 Texniki Refleksiya və Miqyaslanma ($N > 10^7$)
- **Qarşılaşılan real məhdudiyyət:** Benchmark zamanı `insertion_sort` $n=10000$ azalan girişdə `5649.89 ms` (~5.65 saniyə) çəkdi ki, bu da $O(n^2)$ alqoritmlərin böyük datada yararsız olduğunu göstərdi. Həmçinin `quick_sort` sıralı girişlərdə (`ascending` $n=10000$: `87.13 ms`) 3-way partition-ın əlavə swap xərci səbəbindən `merge_sort`-dan (`18.34 ms`) yavaş işlədi.
- **$N > 10^7$ Miqyaslanma Analizi:** $10^7+$ məhsulda Python obyektlərini RAM-da saxlamaq və `merge_sort`-un $O(n)$ köməkçi siyahısını yaratmaq yaddaş limitini (OOM) aşır. İstehsal mühitində bunun qarşısı **External Merge Sort** (diskdə blok-blok çeşidləmə + $k$-yollu birləşdirmə), **B-Tree / verilənlər bazası indeksləməsi** (`(category, price)` indeksi ilə $O(\log N + k)$ aralıq sorğuları) və **paylanmış emal** (shard-lara bölünmüş Spark/Elasticsearch axtarışı) ilə alınır.

### 5.2 AI Şəffaflıq Bəyanatı

**AI istifadəsinin iş bölgüsü, mərhələlər və sorğular:**

Bu layihədə iki AI vasitəsindən istifadə olunub: **Claude (Anthropic)** sorğuların (promptların) hazırlanması, planlaşdırma və yoxlama üçün, **Antigravity** isə kodun, testlərin, benchmarkın və sənədlərin icrası üçün. Antigravity-yə verilən promptların strukturunu Claude hazırlayıb, tələbə onları Antigravity-yə olduğu kimi verib. Nəticələr tələbə tərəfindən öz kompüterində testlər və benchmark işlədilərək, həmçinin Claude ilə GitHub-dakı son versiya təmiz klonla yoxlanılaraq təsdiq edilib.

- **İlkin mərhələ (ideya, repozitoriya skeleti):** Layihənin ilkin strukturu və Part II-nin ilk versiyası Antigravity ilə hazırlanıb.
- **Rubrika auditi və boşluqların bağlanması (Part II):** Claude rubrikaya uyğunluğu yoxlayıb və Antigravity üçün prompt hazırlayıb. Antigravity bu promptla empirik sabitlik ölçməsini (`measure_stability`, `stability_results.csv`), `n=100–10000` benchmarkını, əlavə testləri (cəmi 13), kök `README.md` və `requirements.txt` faylını, `sorters.py` və `search.py`-dakı izahat şərhlərini yazıb və hesabatı yeniləyib.
- **Part I (laboratoriya portfoliosu):** Claude laboratoriya repozitoriyalarını yoxlayıb və Antigravity üçün prompt hazırlayıb. Antigravity bu promptla Lab1–Lab4 kodlarını olduğu kimi köçürüb (SHA-256 ilə yoxlanılıb), README-ləri yazıb, çatışmayan iki mövzu üçün (rekursiya/çeşidləmə, BST/Qraf) sadə Python modullarını yazıb və hesabatı yeniləyib. (Qeyd: orijinal Lab2 repozitoriyasının README faylına əsasən Lab2-nin planı da AI dəstəyi ilə qurulub.)
- **Test yazımı:** 13 unit test Antigravity tərəfindən yazılıb.
- **Yoxlama və debugging:** Claude ilə nəticələr yoxlanılıb (testlərin keçməsi, laboratoriya fayllarının orijinalla müqayisəsi, README və hesabat iddialarının koda uyğunluğu).
- **Hesabatın dəqiqləşdirilməsi:** Bölmə 5.2-dəki yoxlama cümləsinin dəqiqləşdirilməsi Antigravity ilə edilib (Claude tərəfindən hazırlanmış qısa sorğu ilə: 'Yalnız bölmə 5.2-dəki bir cümləni dəqiqləşdir, başqa heç nəyə toxunma').
- **Kodun sadə struktura keçirilməsi:** Part II kodunun paket strukturundan sadə skript strukturuna çevrilməsi Antigravity ilə edilib (Claude tərəfindən hazırlanmış sorğu ilə: 'Alqoritmlərin məntiqini dəyişmə, yalnız fayl yerlərini, importları və yolları dəyişdir').

**Antigravity-yə verilən əsas promptlar (Claude tərəfindən hazırlanıb, qısaldılmış formada):**

1. *Part II boşluqlarının bağlanması:* "Layihə demək olar ki, tamdır; rubrikadakı boşluqları bağla. Sabitliyin empirik ölçülməsini əlavə et (random, ascending, descending girişlər, eyni qiymətli məhsullarda reytinq sırasının pozuntu sayı, `stability_results.csv`), Quick Sort-un sabit olmadığını göstərən deterministik nümunə tap, testləri ən azı 13-ə çatdır (boş, tək element, təkrarlanan açar, sıfır/mənfi dəyər, sıralı və tərs sıralı giriş), benchmarkı n=10000-ə qədər genişləndir (5 təkrar, median), qrafikləri yenilə, kök README və requirements yaz, hesabatı nisbi yollar və real nəticələrlə yenilə. `sorted()`, `.sort()`, `heapq`, `bisect` istifadə etmə. Heç nəyi uydurma, yoxlamadığın şeyi 'yoxlanılıb' demə."
2. *Part I laboratoriya portfoliosu:* "Mənim 4 laboratoriya repozitoriyamı klonla və kodu olduğu kimi `part1_portfolio/` içinə köçür (dəyişmə, formatlama, düzəltmə yoxdur; SHA-256 ilə yoxla). `.vs`, `bin`, `obj` fayllarını köçürmə. Hər laboratoriya üçün yalnız koda əsaslanan qısa README yaz. Rekursiya/çeşidləmə və BST/Qraf üçün laboratoriya işim olmadığı üçün sadə, qısa Python modulları yaz, README-lərdə və hesabatda bunun AI ilə hazırlandığını açıq göstər. Part II fayllarına toxunma, 13 test keçməlidir."
