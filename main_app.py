# main_app.py
import logging
from repositories import ProductRepository
from services import ShoppingCart
from payment import IPaymentProcessor, CashPayment, QrisPayment

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
LOGGER = logging.getLogger("POS_APP")

class PosApp:
    """Aplikasi POS utama sebagai Orchestrator (DIP + SRP)."""

    def __init__(self, repository: ProductRepository, payment_method: IPaymentProcessor):
        self.repository = repository
        self.payment_method = payment_method
        self.cart = ShoppingCart()
        LOGGER.info("POS System is Ready.")

    def display_products(self):
        LOGGER.info("--- DAFTAR PRODUK ---")
        for p in self.repository.get_all():
            LOGGER.info(f"[{p.id}] {p.name} - Rp{p.price:,.0f}")

    def add_item_flow(self):
        pid = input("Masukkan ID Produk: ").upper()
        product = self.repository.get_by_id(pid)

        if not product:
            LOGGER.warning("Produk tidak ditemukan.")
            return

        try:
            qty = int(input("Jumlah: "))
            self.cart.add_item(product, qty)
        except:
            LOGGER.error("Jumlah tidak valid.")

    def checkout(self):
        total = self.cart.total_price
        LOGGER.info(f"Total belanja: Rp{total:,.0f}")

        if self.payment_method.process(total):
            LOGGER.info("Transaksi Berhasil!")
            self.print_receipt()
            self.cart = ShoppingCart()
        else:
            LOGGER.error("Transaksi gagal!")

    def print_receipt(self):
        LOGGER.info("--- STRUK PEMBELIAN ---")
        for item in self.cart.get_items():
            LOGGER.info(f"{item.product.name} x{item.quantity} = Rp{item.subtotal:,.0f}")
        LOGGER.info(f"TOTAL: Rp{self.cart.total_price:,.0f}")
        LOGGER.info("------------------------")

if __name__ == "__main__":
    repo = ProductRepository()

    # DI: inject payment method
    payment_method = CashPayment()

    app = PosApp(repo, payment_method)

    while True:
        print("\n1. Lihat Produk\n2. Tambah Produk\n3. Checkout\n4. Exit")
        choice = input("Pilih: ")

        if choice == "1":
            app.display_products()
        elif choice == "2":
            app.add_item_flow()
        elif choice == "3":
            app.checkout()
        elif choice == "4":
            LOGGER.info("Aplikasi dihentikan.")
            break
        else:
            LOGGER.warning("Pilihan tidak valid.")
