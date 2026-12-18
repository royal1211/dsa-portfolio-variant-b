"""Təsadüfi, artan və azalan girişlər üzərində vaxt ölçməsi (CSV və PNG çıxışı)."""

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
    """Verilmiş ölçü və paylanma üzrə sintetik məhsul siyahısı yaradır."""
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


def measure_sort_time(
    sort_fn, data: list[Product], repeats: int = 3
) -> float:
    """`time.perf_counter` ilə median icra müddətini (millisaniyə ilə) ölçür."""
    timings_ms: list[float] = []
    for _ in range(repeats):
        start = time.perf_counter()
        sort_fn(data, key=lambda p: p.price)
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


def run_benchmarks(output_dir: Path | None = None) -> tuple[Path, Path, Path]:
    """Bütün ölçmələri icra edir, CSV və PNG qrafik fayllarını yaradır."""
    if output_dir is None:
        output_dir = Path(__file__).resolve().parent.parent / "results"
    output_dir.mkdir(parents=True, exist_ok=True)

    sizes = [100, 300, 600, 1000, 1500, 2000]
    distributions = ["random", "ascending", "descending"]
    algorithms = {
        "insertion_sort": insertion_sort,
        "merge_sort": merge_sort,
        "quick_sort": quick_sort,
    }

    rows: list[dict[str, str | int | float]] = []
    range_rows: list[dict[str, int | float]] = []

    for dist in distributions:
        for size in sizes:
            dataset = generate_products(size, dist)
            for algo_name, algo_fn in algorithms.items():
                ms = measure_sort_time(algo_fn, dataset, repeats=3)
                rows.append(
                    {
                        "distribution": dist,
                        "size": size,
                        "algorithm": algo_name,
                        "time_ms": round(ms, 4),
                    }
                )
            if dist == "ascending":
                us = measure_range_search_time(dataset, 50.0, 250.0, repeats=50)
                range_rows.append(
                    {
                        "size": size,
                        "time_us": round(us, 2),
                    }
                )

    csv_path = output_dir / "benchmark_results.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f, fieldnames=["distribution", "size", "algorithm", "time_ms"]
        )
        writer.writeheader()
        writer.writerows(rows)

    range_csv_path = output_dir / "range_search_results.csv"
    with range_csv_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["size", "time_us"])
        writer.writeheader()
        writer.writerows(range_rows)

    png_path = output_dir / "sorting_benchmark.png"
    _plot_results(rows, sizes, distributions, png_path)
    return csv_path, range_csv_path, png_path


def _plot_results(
    rows: list[dict[str, str | int | float]],
    sizes: list[int],
    distributions: list[str],
    png_path: Path,
) -> None:
    """Nəticələri 3 alt-qrafikdə (random, ascending, descending) PNG kimi saxlayır."""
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
        "E-Ticarət Çeşidləmə Mühərriki: Empirik Vaxt Müqayisəsi",
        fontsize=13,
        fontweight="bold",
    )
    fig.tight_layout()
    fig.savefig(png_path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    csv_file, range_csv_file, png_file = run_benchmarks()
    print(f"CSV yaradıldı: {csv_file}")
    print(f"Aralıq axtarışı CSV yaradıldı: {range_csv_file}")
    print(f"PNG yaradıldı: {png_file}")
