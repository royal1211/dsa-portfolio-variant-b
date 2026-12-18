"""E-ticarət məhsul kataloqu üçün məlumat modelləri."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """E-ticarət platformasındakı tək bir məhsulu təmsil edir."""

    product_id: int
    name: str
    category: str
    price: float
    rating: float
    stock: int
    sales_count: int = 0

    def __post_init__(self) -> None:
        if self.price < 0:
            raise ValueError(f"Məhsulun qiyməti mənfi ola bilməz: {self.price}")
        if not (0.0 <= self.rating <= 5.0):
            raise ValueError(f"Reytinq 0.0 ilə 5.0 arasında olmalıdır: {self.rating}")
        if self.stock < 0:
            raise ValueError(f"Stok sayı mənfi ola bilməz: {self.stock}")
        if self.sales_count < 0:
            raise ValueError(f"Satış sayı mənfi ola bilməz: {self.sales_count}")
