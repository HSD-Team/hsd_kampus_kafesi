"""Cafe sınıfının testleri. İlk testler açıktır; K7 testi skip ile kapalıdır."""

import pytest

from kafe.cafe import Cafe
from kafe.errors import EmptyOrderError, MenuItemNotFoundError
from kafe.payments import CashPayment
from kafe.repositories import InMemoryMenuRepository
from tests.sample_data import LATTE, SIMIT, TEA


@pytest.fixture
def cafe() -> Cafe:
    return Cafe(InMemoryMenuRepository([TEA, SIMIT, LATTE]))


def test_add_item_uses_menu(cafe, guest):
    order = cafe.open_order(guest)

    assert cafe.add_item(order, 6, 2) == SIMIT
    with pytest.raises(MenuItemNotFoundError):
        cafe.add_item(order, 99)


def test_empty_order_cannot_be_paid(cafe, guest):
    order = cafe.open_order(guest)

    with pytest.raises(EmptyOrderError):
        cafe.checkout(order, CashPayment(given=100))


@pytest.mark.skip(reason="K7 görevi (⭐ ekstra)")
def test_best_seller(cafe, guest, student):
    assert cafe.best_seller() is None

    first = cafe.open_order(guest)
    cafe.add_item(first, 1, 2)  # 2 çay
    cafe.add_item(first, 6, 1)  # 1 simit
    second = cafe.open_order(student)
    cafe.add_item(second, 6, 3)  # 3 simit

    assert cafe.best_seller() == "Simit"
