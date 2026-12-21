# E-Ticarət Məhsul Axtarışı və Çeşidləmə Mühərriki (Variant B)

Bu layihə **Fərdi Tətbiqi Portfolio və Mini-Case** tapşırığının Variant B həllidir. Part I semestr laboratoriya işlərini (və çatışmayan 2 mövzu üzrə tədris modullarını), Part II isə Python-un daxili `sorted()`, `.sort()`, `heapq` və `bisect` funksiyalarından istifadə etmədən sıfırdan yazılmış e-ticarət axtarış/çeşidləmə mühərrikini əhatə edir.

## Qovluq Strukturu

```text
dsa-portfolio-variant-b/
├── part1_portfolio/
│   ├── 01_linear/
│   │   ├── lab1_linked_list_csharp/
│   │   ├── lab2_playlist_history_queue_csharp/
│   │   └── lab3_queues_python/
│   ├── 02_sorting_recursion/
│   ├── 03_search_hashing/
│   │   └── lab4_hash_tables_python/
│   └── 04_nonlinear_bst_graph/
├── part2_ecommerce_engine/
│   ├── models.py
│   ├── sorters.py
│   ├── search.py
│   ├── benchmark.py
│   ├── test_engine.py
│   └── results/               # CSV nəticələri və PNG qrafiklər
├── report/
│   └── portfolio_report.md    # 5 bölmədən ibarət tam hesabat
├── requirements.txt
└── README.md
```

## Part I: Portfolio Mövzuları

| Mövzu | Qovluq | Dil | Mənbə |
| :--- | :--- | :--- | :--- |
| Xətti strukturlar (Bağlı siyahı) | `part1_portfolio/01_linear/lab1_linked_list_csharp/` | C# | Tələbənin öz laboratoriya işi: [VSA1-Lab1-LinkedList](https://github.com/royal1211/VSA1-Lab1-LinkedList) |
| Xətti strukturlar (Pleylist, Tarixçə, Növbə) | `part1_portfolio/01_linear/lab2_playlist_history_queue_csharp/` | C# | Tələbənin öz laboratoriya işi (plan AI dəstəyi ilə): [Lab2](https://github.com/royal1211/Lab2) |
| Xətti strukturlar (Növbə, Prioritet növbəsi) | `part1_portfolio/01_linear/lab3_queues_python/` | Python | Tələbənin öz laboratoriya işi: [VSA-LAB3](https://github.com/royal1211/VSA-LAB3) |
| Rekursiya və Çeşidləmə | `part1_portfolio/02_sorting_recursion/` | Python | AI (Antigravity) ilə hazırlanıb (laboratoriya işi yoxdur) |
| Axtarış və Heş cədvəlləri | `part1_portfolio/03_search_hashing/lab4_hash_tables_python/` | Python | Tələbənin öz laboratoriya işi: [karatrix-lab4](https://github.com/royal1211/karatrix-lab4) |
| Qeyri-xətti strukturlar (BST və Qraf) | `part1_portfolio/04_nonlinear_bst_graph/` | Python | AI (Antigravity) ilə hazırlanıb (laboratoriya işi yoxdur) |

## Quraşdırma

```powershell
python -m pip install -r requirements.txt
```

## Testlərin İcrası

Layihənin kök qovluğundan:

```powershell
python -m pytest part2_ecommerce_engine/test_engine.py -v
```

## Benchmark, Sabitlik Ölçməsi və Nümunə İcrası

Layihənin kök qovluğundan:

```powershell
python part2_ecommerce_engine/benchmark.py
python part2_ecommerce_engine/sorters.py
```

`benchmark.py` `part2_ecommerce_engine/results/` qovluğunda vaxt (`benchmark_results.csv`, `range_search_results.csv`, `sorting_benchmark.png`) və sabitlik (`stability_results.csv`, `stability_benchmark.png`) fayllarını yaradır. `sorters.py` isə 7 məhsullu sabitlik nümunəsini göstərir.
