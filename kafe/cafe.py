"""Kafenin işleyişi: sipariş açar, ürün ekler, ödemeyi alır."""

from kafe.errors import EmptyOrderError
from kafe.models import Customer, MenuItem, Order
from kafe.payments import PaymentMethod
from kafe.receipt import Receipt
from kafe.repositories import MenuRepository


class Cafe:
    """Kuralların bir arada durduğu sınıf. main.py yalnızca bu sınıfı kullanır. Hazır."""

    def __init__(self, menu: MenuRepository) -> None:
        self.menu = menu
        self.orders: list[Order] = []

    def open_order(self, customer: Customer) -> Order:
        order = Order(customer)
        self.orders.append(order)
        return order

    def add_item(self, order: Order, item_id: int, quantity: int = 1) -> MenuItem:
        """Ürünü siparişe ekler. Ürün menüde yoksa MenuItemNotFoundError fırlatır."""
        item = self.menu.get(item_id)
        order.add(item, quantity)
        return item

    def checkout(self, order: Order, payment: PaymentMethod) -> Receipt:
        """Siparişin ödemesini alır. Boş sipariş ödenemez."""
        if not order.lines:
            raise EmptyOrderError()
        return payment.pay(order.total, order.customer)

    def best_seller(self) -> str | None:
        """Bütün siparişlerde en çok satılan ürünün adı (adetlere göre). Sipariş yoksa None."""
        # TODO(K7) · ⭐ Ekstra: Günün yıldızı
        # Ne yapacaksınız: Bütün siparişlerdeki satırları gezip ürün adına göre adetleri toplayın.
        # Adımlar:
        #   1) counts: dict[str, int] = {}
        #   2) for order in self.orders: for line in order.lines: ... adetleri ekleyin.
        #   3) Sözlük boşsa None döndürün; değilse en büyük adedi olan ürünün adını döndürün.
        #      Eşitlikte önce satılan kazansın (max(counts, key=counts.get) zaten böyle yapar).
        # Bitti mi?: tests/test_cafe.py → test_best_seller skip'siz geçer.
        return None
