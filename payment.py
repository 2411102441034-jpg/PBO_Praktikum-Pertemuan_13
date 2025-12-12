# payment.py
import logging
from abc import ABC, abstractmethod

LOGGER = logging.getLogger("PAYMENT")

class IPaymentProcessor(ABC):
    """Abstraksi pembayaran (DIP). Sama seperti sesi 11 dan 12."""

    @abstractmethod
    def process(self, amount: float) -> bool:
        """Memproses pembayaran sejumlah amount."""
        pass

class CashPayment(IPaymentProcessor):
    """Implementasi pembayaran tunai."""

    def process(self, amount: float) -> bool:
        LOGGER.info(f"Pembayaran tunai diterima: Rp{amount:,.0f}")
        return True

class QrisPayment(IPaymentProcessor):
    """Implementasi pembayaran QRIS (OCP)."""

    def process(self, amount: float) -> bool:
        LOGGER.info(f"Pembayaran QRIS berhasil: Rp{amount:,.0f}")
        return True
