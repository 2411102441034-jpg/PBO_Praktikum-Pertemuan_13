# repositories.py
import logging
from models import Product

LOGGER = logging.getLogger("REPOSITORY")

class ProductRepository:
    """Simulasi database produk."""

    def __init__(self):
        self._products = {
            "P001": Product("P001", "Laptop Gaming", 15000000),
            "P002": Product("P002", "Mouse Wireless", 250000),
            "P003": Product("P003", "Keyboard Mechanical", 800000),
        }
        LOGGER.info("Repository siap dengan 3 produk.")

    def get_all(self):
        return list(self._products.values())

    def get_by_id(self, product_id: str):
        return self._products.get(product_id)
