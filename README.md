# E-Ticarət Məhsul Axtarışı və Çeşidləmə Mühərriki (Variant B)

Bu layihə **Fərdi Tətbiqi Portfolio və Mini-Case** tapşırığının Variant B həllidir. Mühərrik Python-un daxili `sorted()`, `.sort()`, `heapq` və `bisect` funksiyalarından istifadə etmədən sıfırdan yazılmış `insertion_sort`, `merge_sort`, `quick_sort` və `binary_range_search` alqoritmləri üzərində qurulub.

## Qovluq Strukturu

```text
dsa-portfolio-variant-b/
├── part1_portfolio/           # 4 əsas DSA mövzusu (xətti, rekursiya, axtarış/heş, BST/qraf)
├── part2_ecommerce_engine/
│   ├── src/                   # models.py, sorters.py, search.py, benchmark.py
│   ├── tests/                 # test_engine.py (13 unit test)
│   └── results/               # CSV nəticələri və PNG qrafiklər
├── report/
│   └── portfolio_report.md    # 5 bölmədən ibarət tam hesabat
├── requirements.txt
└── README.md
```

## Quraşdırma

```powershell
python -m pip install -r requirements.txt
```

## Testlərin İcrası

Layihənin kök qovluğundan:

```powershell
python -m pytest part2_ecommerce_engine/tests/test_engine.py -v
```

## Benchmark və Sabitlik Ölçmələrinin İcrası

Layihənin kök qovluğundan:

```powershell
python -m part2_ecommerce_engine.src.benchmark
```

Bu əmr `part2_ecommerce_engine/results/` qovluğunda vaxt (`benchmark_results.csv`, `range_search_results.csv`, `sorting_benchmark.png`) və sabitlik (`stability_results.csv`, `stability_benchmark.png`) fayllarını yaradır.
