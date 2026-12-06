"""Model testleri. Görev testleri skip ile kapalıdır; görevi bitirince o satırı silin."""

import pytest

from kafe.errors import InvalidStatusChangeError
from kafe.models import Order, OrderStatus
from tests.sample_data import LATTE, SIMIT, TEA


def test_add_merges_same_item_and_keeps_order(guest):
    order = Order(guest)
    order.add(TEA, 2)
    order.add(SIMIT)
    order.add(TEA)

    assert [(line.item.name, line.quantity) for line in order.lines] == [("Çay", 3), ("Simit", 1)]
    assert order.lines[0].subtotal == 45.0


def test_add_rejects_zero_quantity(guest):
    with pytest.raises(ValueError):
        Order(guest).add(TEA, 0)


def test_new_order_starts_as_received(guest):
    assert Order(guest).status is OrderStatus.RECEIVED


@pytest.mark.skip(reason="K3 görevi")
def test_order_total(guest):
    order = Order(guest)
    assert order.total == 0.0

    order.add(TEA, 2)
    order.add(LATTE)
    assert order.total == 100.0


@pytest.mark.skip(reason="K5 görevi")
def test_advance_status_goes_in_order(guest):
    order = Order(guest)

    assert order.advance_status() is OrderStatus.PREPARING
    assert order.advance_status() is OrderStatus.READY
    assert order.status is OrderStatus.READY


@pytest.mark.skip(reason="K5 görevi")
def test_advance_status_after_ready_raises(guest):
    order = Order(guest, status=OrderStatus.READY)

    with pytest.raises(InvalidStatusChangeError):
        order.advance_status()
