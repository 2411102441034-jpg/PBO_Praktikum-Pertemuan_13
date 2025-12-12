# services.py
import logging
from typing import List
from models import Product, CartItem

LOGGER = logging.getLogger("SERVICES")

class ShoppingCart:
    """Keranjang belanja. (SRP — hanya mengelola item)"""

    def __init__(self):
        self._items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1):
        if product.id in self._items:
            self._items[product.id].quantity += quantity
        else:
            self._items[product.id] = CartItem(product, quantity)
        LOGGER.info(f"Ditambahkan {quantity}x {product.name} ke keranjang.")

    def get_items(self) -> List[CartItem]:
        return list(self._items.values())

    @property
    def total_price(self) -> float:
        return sum(item.subtotal for item in self._items.values())
