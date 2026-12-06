"""Ödeme yöntemleri.

PaymentMethod soyut bir sınıftır: kendisinden nesne oluşturulamaz, yalnızca ondan
türeyen sınıflardan oluşturulur. Ondan türeyen her sınıf pay() metodunu yazmak zorundadır.
Kafe, hangi yöntemle ödendiğini bilmeden payment.pay(...) çağırır.
"""

from abc import ABC, abstractmethod

from kafe.errors import InsufficientCashError, NotAStudentError  # noqa: F401
from kafe.models import Customer
from kafe.receipt import Receipt


class PaymentMethod(ABC):
    """Bütün ödeme yöntemlerinin ortak kalıbı."""

    name: str = "Ödeme"

    @abstractmethod
    def pay(self, amount: float, customer: Customer) -> Receipt:
        """`amount` TL'yi tahsil eder ve fişi döndürür. Ödeme olmazsa CafeError fırlatır."""


class CashPayment(PaymentMethod):
    """Nakit: verilen paradan tutarı alır, para üstünü verir. Hazır örnek."""

    name = "Nakit"

    def __init__(self, given: float) -> None:
        self.given = given

    def pay(self, amount: float, customer: Customer) -> Receipt:
        if self.given < amount:
            raise InsufficientCashError(amount - self.given)
        return Receipt(method=self.name, amount=amount, change=round(self.given - amount, 2))


class CardPayment(PaymentMethod):
    """Kart: tutarın tamamı karttan çekilir, para üstü olmaz."""

    name = "Kart"

    def pay(self, amount: float, customer: Customer) -> Receipt:
        # TODO(K1) · Kolay: Kartla ödeme
        # Ne yapacaksınız: Tutarı olduğu gibi tahsil eden fişi döndürün.
        # Adımlar:
        #   1) CashPayment.pay'e bakın: aynı kalıp, ama para üstü ve para yetmeme kontrolü yok.
        #   2) return Receipt(method=self.name, amount=amount)
        # Bitti mi?: tests/test_payments.py → test_card_payment skip'siz geçer.
        raise NotImplementedError("K1 görevi: kartla ödeme henüz yok")


class StudentCardPayment(PaymentMethod):
    """Öğrenci kartı: %10 indirimli; yalnızca öğrenciler kullanabilir."""

    name = "Öğrenci kartı"
    discount_rate = 0.10

    def pay(self, amount: float, customer: Customer) -> Receipt:
        # TODO(K2) · Orta: Öğrenci kartı
        # Ne yapacaksınız: Öğrenciye %10 indirim yapın; öğrenci değilse ödemeyi reddedin.
        # Adımlar:
        #   1) customer.is_student False ise: raise NotAStudentError()
        #   2) İndirimli tutar: round(amount * (1 - self.discount_rate), 2)
        #   3) return Receipt(method=self.name, amount=indirimli_tutar, note="%10 öğrenci indirimi")
        # Bitti mi?: test_student_card_* testleri skip'siz geçer.
        raise NotImplementedError("K2 görevi: öğrenci kartı henüz yok")
