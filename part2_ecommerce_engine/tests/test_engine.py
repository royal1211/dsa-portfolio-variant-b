"""E-ticarət axtarış və çeşidləmə mühərriki üçün unit testlər (edge cases + stability)."""

import ast
import inspect
import unittest

from part2_ecommerce_engine.src import benchmark as benchmark_module
from part2_ecommerce_engine.src import search as search_module
from part2_ecommerce_engine.src import sorters as sorters_module
from part2_ecommerce_engine.src.benchmark import (
    generate_stability_datasets,
    measure_stability,
)
from part2_ecommerce_engine.src.models import Product
from part2_ecommerce_engine.src.search import (
    binary_range_search,
    binary_search_exact_price,
    query_products,
)
from part2_ecommerce_engine.src.sorters import insertion_sort, merge_sort, quick_sort


def _make_product(
    pid: int,
    price: float,
    name: str | None = None,
    category: str = "Electronics",
    rating: float = 4.5,
    stock: int = 10,
    sales_count: int = 5,
) -> Product:
    return Product(
        product_id=pid,
        name=name or f"Item-{pid}",
        category=category,
        price=price,
        rating=rating,
        stock=stock,
        sales_count=sales_count,
    )


class TestEcommerceEngine(unittest.TestCase):
    """Edge case, sabitlik (stability) və inteqrasiya testləri."""

    ALL_SORTERS = (insertion_sort, merge_sort, quick_sort)

    def _assert_sorted_by_price(self, items: list[Product], reverse: bool = False) -> None:
        for i in range(len(items) - 1):
            if reverse:
                self.assertGreaterEqual(items[i].price, items[i + 1].price)
            else:
                self.assertLessEqual(items[i].price, items[i + 1].price)

    def test_edge_case_empty_list(self) -> None:
        """Edge Case 1: Boş siyahı bütün çeşidləmə və axtarış funksiyalarında xətasız işləməlidir."""
        for sorter in self.ALL_SORTERS:
            self.assertEqual(sorter([], key=lambda p: p.price), [])
        self.assertEqual(binary_range_search([], 10.0, 50.0), [])
        self.assertEqual(binary_search_exact_price([], 10.0), -1)

    def test_edge_case_single_element(self) -> None:
        """Edge Case 2: Tək elementli siyahı."""
        p = _make_product(1, 99.99)
        for sorter in self.ALL_SORTERS:
            self.assertEqual(sorter([p], key=lambda x: x.price), [p])
        self.assertEqual(binary_range_search([p], 50.0, 100.0), [p])
        self.assertEqual(binary_range_search([p], 100.0, 200.0), [])

    def test_edge_case_already_sorted_and_reverse_sorted(self) -> None:
        """Edge Case 3: Artıq artan və tam azalan sırada olan siyahılar."""
        asc = [_make_product(i, float(i * 10)) for i in range(1, 8)]
        desc = list(reversed(asc))

        for sorter in self.ALL_SORTERS:
            res_asc = sorter(asc, key=lambda p: p.price)
            res_desc = sorter(desc, key=lambda p: p.price)
            self._assert_sorted_by_price(res_asc)
            self._assert_sorted_by_price(res_desc)
            self.assertEqual([p.product_id for p in res_asc], [1, 2, 3, 4, 5, 6, 7])
            self.assertEqual([p.product_id for p in res_desc], [1, 2, 3, 4, 5, 6, 7])

            res_rev = sorter(asc, key=lambda p: p.price, reverse=True)
            self._assert_sorted_by_price(res_rev, reverse=True)
            self.assertEqual([p.product_id for p in res_rev], [7, 6, 5, 4, 3, 2, 1])

    def test_edge_case_all_duplicate_prices(self) -> None:
        """Edge Case 4: Bütün məhsulların qiyməti eyni olduqda."""
        items = [_make_product(i, 49.90) for i in range(1, 7)]
        for sorter in self.ALL_SORTERS:
            res = sorter(items, key=lambda p: p.price)
            self.assertEqual(len(res), len(items))
            self.assertEqual({p.product_id for p in res}, {1, 2, 3, 4, 5, 6})

        sorted_items = merge_sort(items, key=lambda p: p.price)
        self.assertEqual(len(binary_range_search(sorted_items, 49.90, 49.90)), 6)

    def test_edge_case_binary_range_boundaries_and_invalid_range(self) -> None:
        """Edge Case 5: Aralıq axtarışında sərhəd halları və min > max halı."""
        items = [
            _make_product(1, 10.0),
            _make_product(2, 20.0),
            _make_product(3, 20.0),
            _make_product(4, 35.0),
            _make_product(5, 50.0),
        ]
        # Sərhəd daxil olmaqla [20.0, 35.0]
        in_range = binary_range_search(items, 20.0, 35.0)
        self.assertEqual([p.product_id for p in in_range], [2, 3, 4])

        # Hamısından kiçik və ya hamısından böyük aralıq
        self.assertEqual(binary_range_search(items, 0.0, 5.0), [])
        self.assertEqual(binary_range_search(items, 60.0, 100.0), [])

        # min_price > max_price
        self.assertEqual(binary_range_search(items, 40.0, 20.0), [])

    def test_edge_case_invalid_product_validation(self) -> None:
        """Edge Case 6: Mənfi qiymət, səhv reytinq və mənfi stok xəta verməlidir."""
        with self.assertRaises(ValueError):
            _make_product(1, -5.0)
        with self.assertRaises(ValueError):
            _make_product(2, 10.0, rating=5.5)
        with self.assertRaises(ValueError):
            _make_product(3, 10.0, stock=-1)

    def test_stability_insertion_and_merge_sort(self) -> None:
        """Sabitlik (Stability) testi: eyni qiymətli məhsulların ilkin sırası qorunmalıdır."""
        items = [
            _make_product(101, 25.0, name="Alpha"),
            _make_product(102, 15.0, name="Beta"),
            _make_product(103, 25.0, name="Gamma"),
            _make_product(104, 15.0, name="Delta"),
            _make_product(105, 25.0, name="Epsilon"),
        ]
        for stable_sorter in (insertion_sort, merge_sort):
            res = stable_sorter(items, key=lambda p: p.price)
            self.assertEqual(
                [p.product_id for p in res],
                [102, 104, 101, 103, 105],
                msg=f"{stable_sorter.__name__} sabitliyi pozdu!",
            )

    def test_query_products_integration(self) -> None:
        """Mühərrikin filtr + aralıq axtarışı + çeşidləmə inteqrasiyası."""
        catalog = [
            _make_product(1, 120.0, category="Electronics", rating=4.8),
            _make_product(2, 45.0, category="Books", rating=4.9),
            _make_product(3, 85.0, category="Electronics", rating=3.5),
            _make_product(4, 150.0, category="Electronics", rating=4.6),
            _make_product(5, 200.0, category="Electronics", rating=4.9),
        ]
        result = query_products(
            catalog,
            min_price=80.0,
            max_price=160.0,
            category="Electronics",
            min_rating=4.0,
            sort_by="rating",
            algorithm="quick",
            reverse=True,
        )
        self.assertEqual([p.product_id for p in result], [1, 4])

    def test_no_builtin_sort_or_bisect_used(self) -> None:
        """src/ modullarında sorted/sort/heapq/bisect istifadə olunmadığını AST ilə yoxlayır."""
        for mod in (sorters_module, search_module, benchmark_module):
            tree = ast.parse(inspect.getsource(mod))
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        self.assertNotIn(alias.name, {"heapq", "bisect"})
                elif isinstance(node, ast.ImportFrom):
                    self.assertNotIn(node.module, {"heapq", "bisect"})
                elif isinstance(node, ast.Call):
                    if isinstance(node.func, ast.Name):
                        self.assertNotEqual(node.func.id, "sorted")
                    elif isinstance(node.func, ast.Attribute):
                        self.assertNotEqual(node.func.attr, "sort")

    def test_edge_case_zero_price_products(self) -> None:
        """Sıfır qiymətli (0.0) məhsulların hər 3 alqoritmlə düzgün sıralanması."""
        items = [
            _make_product(1, 15.0),
            _make_product(2, 0.0),
            _make_product(3, 5.0),
            _make_product(4, 0.0),
        ]
        for sorter in self.ALL_SORTERS:
            res = sorter(items, key=lambda p: p.price)
            self._assert_sorted_by_price(res)
            self.assertEqual([p.price for p in res], [0.0, 0.0, 5.0, 15.0])

    def test_generic_key_with_negative_and_zero_numbers(self) -> None:
        """Mənfi və sıfır ədədlər ([-3, 0, -1, 5, 0]) üzərində ümumi key ilə sıralama."""
        nums = [-3, 0, -1, 5, 0]
        for sorter in self.ALL_SORTERS:
            res = sorter(nums, key=lambda x: x)
            self.assertEqual(res, [-3, -1, 0, 0, 5])

    def test_stability_large_duplicate_dataset(self) -> None:
        """n=500 təkrarlanan qiymətli məlumatda Insertion və Merge Sort sabitliyi (0 pozuntu)."""
        scenarios = generate_stability_datasets(500, seed=42)
        for scenario_name, data in scenarios.items():
            for stable_sorter in (insertion_sort, merge_sort):
                out = stable_sorter(list(data), key=lambda p: p.price)
                violations = measure_stability(data, out)
                self.assertEqual(
                    violations,
                    0,
                    msg=f"{stable_sorter.__name__} ({scenario_name}) sabitliyi pozdu!",
                )

    def test_quick_sort_instability_demonstration(self) -> None:
        """Deterministik 7 elementli nümunədə Quick Sort-un qeyri-sabitliyini göstərir."""
        items = [
            _make_product(1, 20.0, rating=5.0),
            _make_product(2, 10.0, rating=4.9),
            _make_product(3, 20.0, rating=4.8),
            _make_product(4, 30.0, rating=4.7),
            _make_product(5, 20.0, rating=4.6),
            _make_product(6, 10.0, rating=4.5),
            _make_product(7, 20.0, rating=4.4),
        ]
        ins_ids = [p.product_id for p in insertion_sort(items, key=lambda p: p.price)]
        mrg_ids = [p.product_id for p in merge_sort(items, key=lambda p: p.price)]
        qck_ids = [p.product_id for p in quick_sort(items, key=lambda p: p.price)]

        self.assertEqual(ins_ids, [2, 6, 1, 3, 5, 7, 4])
        self.assertEqual(mrg_ids, [2, 6, 1, 3, 5, 7, 4])
        self.assertEqual(qck_ids, [2, 6, 3, 7, 5, 1, 4])
        self.assertGreater(measure_stability(items, quick_sort(items, key=lambda p: p.price)), 0)


if __name__ == "__main__":
    unittest.main()
