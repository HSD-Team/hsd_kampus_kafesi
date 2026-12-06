"""Kampüs Kafesi: konsoldan sipariş alan program.

Çalıştırmak için: python main.py
main.py yalnızca sınıfları kullanır; kurallar (toplam, indirim, durum) sınıfların içinde.
"""

from kafe.cafe import Cafe
from kafe.errors import CafeError
from kafe.models import Customer, MenuItem, Order
from kafe.payments import CardPayment, CashPayment, PaymentMethod, StudentCardPayment
from kafe.repositories import InMemoryMenuRepository, JsonMenuRepository, MenuRepository

MENU_FILE = "data/menu.json"

# K4 bitene kadar kullanılan küçük yedek menü.
BACKUP_MENU = [
    MenuItem(1, "Çay", 15.0, "içecek"),
    MenuItem(6, "Simit", 20.0, "yiyecek"),
]


def load_menu() -> MenuRepository:
    menu = JsonMenuRepository(MENU_FILE)
    if menu.list_items():
        return menu
    print(f"({MENU_FILE} henüz okunmuyor, yedek menü kullanılıyor: K4 görevi bekliyor)")
    return InMemoryMenuRepository(BACKUP_MENU)


def print_menu(menu: MenuRepository) -> None:
    print("\nMenü:")
    for item in menu.list_items():
        print(f"  {item.id:>2}. {item.name:<16} {item.price:>6.2f} TL")


def choose_payment() -> PaymentMethod:
    while True:
        choice = input("Ödeme: 1) Nakit  2) Kart  3) Öğrenci kartı > ").strip()
        if choice == "1":
            try:
                given = float(input("Verilen para (TL): ").replace(",", "."))
            except ValueError:
                print("  Bir sayı yazın, ör. 100")
                continue
            return CashPayment(given)
        if choice == "2":
            return CardPayment()
        if choice == "3":
            return StudentCardPayment()
        print("  1, 2 ya da 3 yazın.")


def show_status(order: Order) -> None:
    steps = [order.status.value]
    for _ in range(2):
        new_status = order.advance_status()
        if new_status.value == steps[-1]:
            print("Sipariş durumu:", steps[0], "(ilerlemiyor: K5 görevi bekliyor)")
            return
        steps.append(new_status.value)
    print("Sipariş durumu:", " → ".join(steps))


def take_order(cafe: Cafe, customer: Customer) -> None:
    order = cafe.open_order(customer)
    print_menu(cafe.menu)
    print("Ürün numarası ve adet yazın (ör. 1 2). Bitirmek için boş Enter'a basın.")
    while True:
        line = input("> ").strip()
        if not line:
            break
        parts = line.split()
        try:
            item_id = int(parts[0])
            quantity = int(parts[1]) if len(parts) > 1 else 1
            item = cafe.add_item(order, item_id, quantity)
            print(f"  + {quantity} x {item.name}")
        except ValueError:
            print("  Ürün numarası ve adet sayı olmalı, ör. 1 2")
        except CafeError as error:
            print(f"  {error}")

    if not order.lines:
        print("Sipariş boş; iptal edildi.")
        return

    if order.total:
        print(f"Sipariş toplamı: {order.total:.2f} TL")
    else:
        print("Sipariş toplamı: — (K3 görevi bekliyor)")

    while True:
        payment = choose_payment()
        try:
            receipt = cafe.checkout(order, payment)
            break
        except NotImplementedError as error:
            print(f"  Bu ödeme yöntemi henüz yok ({error}). Başka bir yöntem seçin.")
        except CafeError as error:
            print(f"  {error}")

    print()
    print(receipt)
    show_status(order)


def main() -> None:
    print("=== Kampüs Kafesi ===")
    cafe = Cafe(load_menu())
    while True:
        name = input("\nMüşteri adı (bitirmek için boş Enter): ").strip()
        if not name:
            break
        is_student = input("Öğrenci mi? (e/h): ").strip().lower() == "e"
        take_order(cafe, Customer(name, is_student))

    if cafe.orders:
        print("\nGünün yıldızı:", cafe.best_seller() or "— (K7 ⭐ görevi bekliyor)")
    print("Görüşmek üzere!")


if __name__ == "__main__":
    main()
