"""Təsadüfi, artan və azalan girişlər üzərində vaxt və sabitlik (stability) ölçməsi."""

from __future__ import annotations

import csv
from pathlib import Path
import random
import statistics
import time

from .models import Product
from .search import binary_range_search
from .sorters import insertion_sort, merge_sort, quick_sort


def generate_products(n: int, distribution: str, seed: int = 42) -> list[Product]:
    """Vaxt ölçməsi üçün verilmiş ölçü və paylanma üzrə sintetik məhsul siyahısı yaradır."""
    rng = random.Random(seed)
    categories = ["Electronics", "Books", "Home", "Fashion", "Sports"]

    if distribution == "ascending":
        prices = [round(10.0 + i * 0.5, 2) for i in range(n)]
    elif distribution == "descending":
        prices = [round(10.0 + (n - 1 - i) * 0.5, 2) for i in range(n)]
    elif distribution == "random":
        prices = [round(rng.uniform(5.0, 2000.0), 2) for _ in range(n)]
    else:
        raise ValueError(f"Naməlum paylanma növü: {distribution}")

    products: list[Product] = []
    for i, price in enumerate(prices):
        products.append(
            Product(
                product_id=i + 1,
                name=f"Product-{i + 1}",
                category=categories[i % len(categories)],
                price=price,
                rating=round(rng.uniform(1.0, 5.0), 2),
                stock=rng.randint(0, 200),
                sales_count=rng.randint(0, 5000),
            )
        )
    return products


def generate_stability_datasets(
    n: int, seed: int = 42
) -> dict[str, list[Product]]:
    """
    Sabitlik ölçməsi üçün 3 ssenari (random, ascending, descending) qurur.

    Məhsullar əvvəlcə reytinqə görə azalan sırada merge_sort ilə düzülür (platformanın ilkin sırası),
    qiymətlər isə təkrarların çox olması üçün [1, max(10, n // 20)] aralığından seçilir.
    """
    rng = random.Random(seed)
    categories = ["Electronics", "Books", "Home", "Fashion", "Sports"]
    max_price = max(10, n // 20)

    raw_products = [
        Product(
            product_id=i + 1,
            name=f"Product-{i + 1}",
            category=categories[i % len(categories)],
            price=float(rng.randint(1, max_price)),
            rating=round(rng.uniform(1.0, 5.0), 2),
            stock=rng.randint(0, 200),
            sales_count=rng.randint(0, 5000),
        )
        for i in range(n)
    ]

    # Platformanın əvvəlki reytinq sırası (reytinqə görə azalan, öz merge_sort-umuzla).
    rating_sorted = merge_sort(raw_products, key=lambda p: p.rating, reverse=True)

    return {
        "random": list(rating_sorted),
        "ascending": merge_sort(rating_sorted, key=lambda p: p.price, reverse=False),
        "descending": merge_sort(rating_sorted, key=lambda p: p.price, reverse=True),
    }


def measure_stability(
    products_before: list[Product], products_after: list[Product]
) -> int:
    """
    Eyni qiymətli məhsul cütləri arasında girişdəki nisbi sıranın pozulma sayını qaytarır.
    Pozuntu sayı 0 olarsa alqoritm həmin giriş üçün sabit (stable) hesab olunur.
    """
    initial_pos = {p.product_id: idx for idx, p in enumerate(products_before)}
    violations = 0
    n = len(products_after)
    i = 0
    while i < n:
        j = i + 1
        while j < n and products_after[j].price == products_after[i].price:
            j += 1
        # [i, j) aralığındakı bütün eyni qiymətli cütləri yoxlayırıq.
        for a in range(i, j):
            pos_a = initial_pos[products_after[a].product_id]
            for b in range(a + 1, j):
                if pos_a > initial_pos[products_after[b].product_id]:
                    violations += 1
        i = j
    return violations


def measure_sort_time(sort_fn, data: list[Product], repeats: int = 5) -> float:
    """`time.perf_counter` ilə median icra müddətini (millisaniyə ilə) ölçür."""
    timings_ms: list[float] = []
    for _ in range(repeats):
        copy_data = list(data)
        start = time.perf_counter()
        sort_fn(copy_data, key=lambda p: p.price)
        elapsed_ms = (time.perf_counter() - start) * 1000.0
        timings_ms.append(elapsed_ms)
    return statistics.median(timings_ms)


def measure_range_search_time(
    sorted_data: list[Product], min_price: float, max_price: float, repeats: int = 50
) -> float:
    """Binary range search üçün median icra müddətini (mikrosaniyə ilə) ölçür."""
    timings_us: list[float] = []
    for _ in range(repeats):
        start = time.perf_counter()
        binary_range_search(sorted_data, min_price, max_price)
        elapsed_us = (time.perf_counter() - start) * 1_000_000.0
        timings_us.append(elapsed_us)
    return statistics.median(timings_us)


def run_benchmarks(output_dir: Path | None = None) -> tuple[Path, Path, Path, Path, Path]:
    """Vaxt və sabitlik ölçmələrini icra edir, CSV və PNG fayllarını yaradır."""
    if output_dir is None:
        output_dir = Path(__file__).resolve().parent.parent / "results"
    output_dir.mkdir(parents=True, exist_ok=True)

    sizes = [100, 500, 1000, 2000, 5000, 10000]
    stability_sizes = [100, 500, 1000, 2000]
    distributions = ["random", "ascending", "descending"]
    algorithms = {
        "insertion_sort": insertion_sort,
        "merge_sort": merge_sort,
        "quick_sort": quick_sort,
    }

    time_rows: list[dict[str, str | int | float]] = []
    range_rows: list[dict[str, int | float]] = []

    for dist in distributions:
        for size in sizes:
            dataset = generate_products(size, dist)
            for algo_name, algo_fn in algorithms.items():
                ms = measure_sort_time(algo_fn, dataset, repeats=5)
                time_rows.append(
                    {
                        "distribution": dist,
                        "size": size,
                        "algorithm": algo_name,
                        "time_ms": round(ms, 4),
                    }
                )
            if dist == "ascending":
                us = measure_range_search_time(dataset, 50.0, 250.0, repeats=50)
                range_rows.append({"size": size, "time_us": round(us, 2)})

    stability_rows: list[dict[str, str | int | bool]] = []
    for size in stability_sizes:
        scenarios = generate_stability_datasets(size)
        for scenario_name, scenario_data in scenarios.items():
            for algo_name, algo_fn in algorithms.items():
                sorted_out = algo_fn(list(scenario_data), key=lambda p: p.price)
                violations = measure_stability(scenario_data, sorted_out)
                stability_rows.append(
                    {
                        "scenario": scenario_name,
                        "n": size,
                        "algorithm": algo_name,
                        "violations": violations,
                        "stable": violations == 0,
                    }
                )

    csv_path = output_dir / "benchmark_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["distribution", "size", "algorithm", "time_ms"]
        )
        writer.writeheader()
        writer.writerows(time_rows)

    range_csv_path = output_dir / "range_search_results.csv"
    with range_csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["size", "time_us"])
        writer.writeheader()
        writer.writerows(range_rows)

    stability_csv_path = output_dir / "stability_results.csv"
    with stability_csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["scenario", "n", "algorithm", "violations", "stable"]
        )
        writer.writeheader()
        writer.writerows(stability_rows)

    png_path = output_dir / "sorting_benchmark.png"
    _plot_time_results(time_rows, sizes, distributions, png_path)

    stability_png_path = output_dir / "stability_benchmark.png"
    _plot_stability_results(stability_rows, 2000, distributions, stability_png_path)

    return csv_path, range_csv_path, stability_csv_path, png_path, stability_png_path


def _plot_time_results(
    rows: list[dict[str, str | int | float]],
    sizes: list[int],
    distributions: list[str],
    png_path: Path,
) -> None:
    """Vaxt nəticələrini 3 alt-qrafikdə (random, ascending, descending) PNG kimi saxlayır."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    titles = {
        "random": "Təsadüfi Giriş (Random)",
        "ascending": "Artan Giriş (Ascending)",
        "descending": "Azalan Giriş (Descending)",
    }
    styles = {
        "insertion_sort": ("o-", "#d62728", "Insertion Sort"),
        "merge_sort": ("s-", "#1f77b4", "Merge Sort"),
        "quick_sort": ("^-", "#2ca02c", "Quick Sort"),
    }

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8), sharey=False)
    for ax, dist in zip(axes, distributions):
        for algo_name, (marker, color, label) in styles.items():
            ys = [
                float(r["time_ms"])
                for r in rows
                if r["distribution"] == dist and r["algorithm"] == algo_name
            ]
            ax.plot(sizes, ys, marker, color=color, label=label, linewidth=2)
        ax.set_title(titles[dist], fontsize=11, fontweight="bold")
        ax.set_xlabel("Məhsul sayı (n)")
        ax.set_ylabel("İcra müddəti (ms)")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()

    fig.suptitle(
        "E-Ticarət Çeşidləmə Mühərriki: Empirik Vaxt Müqayisəsi (median 5 təkrar)",
        fontsize=13,
        fontweight="bold",
    )
    fig.tight_layout()
    fig.savefig(png_path, dpi=150)
    plt.close(fig)


def _plot_stability_results(
    rows: list[dict[str, str | int | bool]],
    target_n: int,
    scenarios: list[str],
    png_path: Path,
) -> None:
    """n=target_n üçün hər ssenaridə alqoritm başına sabitlik pozuntu sayını sütun diaqramında göstərir."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    algo_order = ["insertion_sort", "merge_sort", "quick_sort"]
    labels = ["Insertion Sort", "Merge Sort", "Quick Sort"]
    colors = ["#d62728", "#1f77b4", "#2ca02c"]
    bar_width = 0.25

    fig, ax = plt.subplots(figsize=(9, 4.8))
    x_positions = list(range(len(scenarios)))

    for idx, (algo_name, label, color) in enumerate(zip(algo_order, labels, colors)):
        offsets = [x + (idx - 1) * bar_width for x in x_positions]
        vals = [
            int(r["violations"])
            for s in scenarios
            for r in rows
            if int(r["n"]) == target_n
            and r["scenario"] == s
            and r["algorithm"] == algo_name
        ]
        bars = ax.bar(offsets, vals, width=bar_width, label=label, color=color)
        for bar, val in zip(bars, vals):
            ax.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height(),
                str(val),
                ha="center",
                va="bottom",
                fontsize=9,
            )

    ax.set_xticks(x_positions)
    ax.set_xticklabels(["Random", "Ascending", "Descending"])
    ax.set_xlabel("Giriş Ssenarisi")
    ax.set_ylabel("Sıra Pozuntusu Sayı (Violations)")
    ax.set_title(
        f"Sabitlik (Stability) Ölçməsi: Pozuntu Sayları (n = {target_n})",
        fontsize=12,
        fontweight="bold",
    )
    ax.grid(True, axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    fig.savefig(png_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    csv_f, range_f, stab_f, png_f, stab_png_f = run_benchmarks()
    print(f"Vaxt CSV: {csv_f}")
    print(f"Aralıq axtarışı CSV: {range_f}")
    print(f"Sabitlik CSV: {stab_f}")
    print(f"Vaxt PNG: {png_f}")
    print(f"Sabitlik PNG: {stab_png_f}")
