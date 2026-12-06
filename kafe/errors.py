"""Kafenin kendi hata sınıfları. Hazır.

Hepsi CafeError'dan türer; böylece main.py tek bir `except CafeError` ile
hepsini yakalayıp mesajı kullanıcıya gösterebilir.
"""


class CafeError(Exception):
    """Kafe kurallarından biri bozulunca fırlatılır. Mesajı kullanıcıya gösterilebilir."""


class MenuItemNotFoundError(CafeError):
    def __init__(self, item_id: int) -> None:
        super().__init__(f"Menüde {item_id} numaralı ürün yok")
        self.item_id = item_id


class EmptyOrderError(CafeError):
    def __init__(self) -> None:
        super().__init__("Sipariş boş; önce ürün ekleyin")


class InsufficientCashError(CafeError):
    def __init__(self, missing: float) -> None:
        super().__init__(f"Para yetmiyor: {missing:.2f} TL eksik")
        self.missing = missing


class NotAStudentError(CafeError):
    def __init__(self) -> None:
        super().__init__("Öğrenci kartı yalnızca öğrenciler içindir")


class InvalidStatusChangeError(CafeError):
    """Sipariş durumu geçersiz bir duruma geçirilmek istendiğinde fırlatılır."""
