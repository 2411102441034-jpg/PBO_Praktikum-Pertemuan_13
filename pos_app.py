import logging
from dataclasses import dataclass
from abc import ABC, abstractmethod

# SETUP LOGGING
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
LOGGER = logging.getLogger("POS_APP")

# MODEL SEDERHANA (PRODUCT, CART_ITEM, ORDER)
@dataclass
class Product:
    id: str
    name: str
    price: float

@dataclass
class CartItem:
    product: Product
    quantity: int

    @property
    def subtotal(self) -> float:
        return self.product.price * self.quantity

@dataclass
class Order:
    customer_name: str
    total_price: float
    status: str = "open"

# ABSTRAKSI PEMBAYARAN (DIP)
class IPaymentProcessor(ABC):
    @abstractmethod
    def process(self, amount: float) -> bool:
        pass

# IMPLEMENTASI PEMBAYARAN (CASH / QRIS / DEBIT)
class CashPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"[CASH] Pembayaran tunai: Rp{amount:,.0f}")
        return True


class QrisPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"[QRIS] Pembayaran QRIS: Rp{amount:,.0f}")
        return True

# CHALLENGE: IMPLEMENTASI BARU (OCP/DIP)
class DebitCardPayment(IPaymentProcessor):
    def process(self, amount: float) -> bool:
        LOGGER.info(f"[DEBIT] Pembayaran Debit Card: Rp{amount:,.0f}")
        return True

# REPOSITORY PRODUK (SIMULASI DATABASE)
class ProductRepository:
    def __init__(self):
        self._products = {
            "P001": Product("P001", "Laptop Gaming", 15000000),
            "P002": Product("P002", "Mouse Wireless", 250000),
            "P003": Product("P003", "Keyboard Mechanical", 800000),
        }
        LOGGER.info("ProductRepository siap dengan 3 produk.")

    def get_all(self):
        return list(self._products.values())

    def get_by_id(self, pid: str):
        return self._products.get(pid)

# SERVICE: KERANJANG BELANJA
class ShoppingCart:
    """SRP: Hanya mengelola keranjang."""

    def __init__(self):
        self._items: dict[str, CartItem] = {}

    def add_item(self, product: Product, quantity: int = 1):
        if product.id in self._items:
            self._items[product.id].quantity += quantity
        else:
            self._items[product.id] = CartItem(product, quantity)
        LOGGER.info(f"{quantity}x {product.name} ditambahkan ke keranjang.")

    @property
    def total_price(self) -> float:
        return sum(item.subtotal for item in self._items.values())

    def get_items(self):
        return list(self._items.values())

# POS APPLICATION (ORCHESTRATOR) – TIDAK BOLEH DIUBAH!
class PosApp:
    """
    Kelas Aplikasi Utama — Sesuai ketentuan:
    ❗ TIDAK BOLEH DIUBAH (Challenge DIP/OCP)
    """

    def __init__(self, repository: ProductRepository, payment_method: IPaymentProcessor):
        self.repository = repository
        self.payment_method = payment_method
        self.cart = ShoppingCart()
        LOGGER.info("POS System Initialized.")

    def display_products(self):
        LOGGER.info("--- DAFTAR PRODUK ---")
        for p in self.repository.get_all():
            LOGGER.info(f"[{p.id}] {p.name} – Rp{p.price:,.0f}")

    def add_item_flow(self):
        pid = input("Masukkan ID Produk: ").upper()
        product = self.repository.get_by_id(pid)

        if not product:
            LOGGER.warning("Produk tidak ditemukan.")
            return

        try:
            qty = int(input("Jumlah: "))
            self.cart.add_item(product, qty)
        except ValueError:
            LOGGER.error("Jumlah tidak valid.")

    def checkout(self):
        total = self.cart.total_price

        if total <= 0:
            LOGGER.warning("Keranjang kosong.")
            return

        LOGGER.info(f"Total Belanja: Rp{total:,.0f}")

        if self.payment_method.process(total):
            LOGGER.info("Transaksi Berhasil!")
            self.print_receipt()
            self.cart = ShoppingCart()  # Reset
        else:
            LOGGER.error("Transaksi Gagal")

    def print_receipt(self):
        LOGGER.info("--- STRUK PEMBELIAN ---")
        for item in self.cart.get_items():
            LOGGER.info(f"{item.product.name} x{item.quantity} = Rp{item.subtotal:,.0f}")
        LOGGER.info(f"TOTAL = Rp{self.cart.total_price:,.0f}")
        LOGGER.info("------------------------")

# MAIN APP — TITIK MASUK (OCP/DIP CHALLENGE)
if __name__ == "__main__":
    repo = ProductRepository()

    # 💥 Sesuai perintah tugas:
    # Ganti CashPayment() → DebitCardPayment()
    payment_method = DebitCardPayment()

    app = PosApp(repo, payment_method)

    # CLI Final
    while True:
        print("\n=== MENU KASIR ===")
        print("1. Tampilkan Produk")
        print("2. Tambah Produk ke Keranjang")
        print("3. Checkout")
        print("4. Keluar")

        pilihan = input("Pilih menu (1-4): ")

        if pilihan == "1":
            app.display_products()
        elif pilihan == "2":
            app.add_item_flow()
        elif pilihan == "3":
            app.checkout()
        elif pilihan == "4":
            LOGGER.info("Aplikasi dihentikan.")
            break
        else:
            LOGGER.warning("Pilihan tidak valid.")
