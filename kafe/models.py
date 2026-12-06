"""Kafenin veri sınıfları: ürün, müşteri, sipariş."""

from dataclasses import dataclass, field
from enum import Enum

from kafe.errors import InvalidStatusChangeError  # K5'te kullanacaksınız  # noqa: F401


@dataclass
class MenuItem:
    """Menüdeki bir ürün.

    @dataclass, __init__ ve __repr__ metotlarını bizim yerimize yazar:
    MenuItem(1, "Çay", 15.0, "içecek") hemen çalışır.
    """

    id: int
    name: str
    price: float
    category: str


@dataclass
class Customer:
    name: str
    is_student: bool = False


class OrderStatus(Enum):
    """Siparişin durumu. Değerler ekranda gösterilen Türkçe adlardır."""

    RECEIVED = "Alındı"
    PREPARING = "Hazırlanıyor"
    READY = "Hazır"


@dataclass
class OrderLine:
    """Siparişteki bir satır: hangi üründen kaç tane."""

    item: MenuItem
    quantity: int

    @property
    def subtotal(self) -> float:
        """Bu satırın tutarı. @property sayesinde metot değil alan gibi okunur: line.subtotal"""
        return self.item.price * self.quantity


@dataclass
class Order:
    customer: Customer
    # Liste gibi değiştirilebilen varsayılan değerler dataclass'ta böyle yazılır;
    # yoksa bütün siparişler aynı listeyi paylaşırdı.
    lines: list[OrderLine] = field(default_factory=list)
    status: OrderStatus = OrderStatus.RECEIVED

    def add(self, item: MenuItem, quantity: int = 1) -> None:
        """Ürünü siparişe ekler; aynı ürün zaten varsa adedini artırır. Hazır."""
        if quantity < 1:
            raise ValueError("Adet en az 1 olmalı")
        for line in self.lines:
            if line.item.id == item.id:
                line.quantity += quantity
                return
        self.lines.append(OrderLine(item, quantity))

    @property
    def total(self) -> float:
        """Siparişin toplam tutarı (TL), 2 basamağa yuvarlanmış. Sipariş boşsa 0.0."""
        # TODO(K3) · Kolay: Sipariş toplamı
        # Ne yapacaksınız: Bütün satırların tutarını toplayın.
        # Adımlar:
        #   1) Her satırın tutarı hazır: line.subtotal (fiyat × adet)
        #   2) self.lines üzerinde dönüp hepsini toplayın (döngüyle ya da sum(...) ile).
        #   3) round(toplam, 2) döndürün.
        # Bitti mi?: tests/test_models.py → test_order_total skip'siz geçer.
        return 0.0

    def advance_status(self) -> OrderStatus:
        """Siparişi bir sonraki duruma geçirir ve yeni durumu döndürür.

        Sıra: Alındı → Hazırlanıyor → Hazır. Hazır olan sipariş ilerletilemez.
        """
        # TODO(K5) · Orta: Sipariş durumu
        # Ne yapacaksınız: Durumu sıradaki duruma geçirin.
        # Adımlar:
        #   1) Şu anki durum OrderStatus.READY ise:
        #      raise InvalidStatusChangeError("Sipariş zaten hazır")
        #   2) Sıradaki durumu bulun. list(OrderStatus) durumları tanımlandıkları sırayla verir;
        #      .index(self.status) ile şu anki durumun yerini bulup bir sonrakini alın.
        #   3) Yeni durumu self.status'a yazın ve döndürün.
        # Bitti mi?: test_advance_status_* testleri skip'siz geçer.
        return self.status
