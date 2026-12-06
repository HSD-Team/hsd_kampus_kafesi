"""Ödeme testleri. Nakit testleri baştan beri açıktır; görev testleri skip ile kapalıdır."""

import pytest

from kafe.errors import InsufficientCashError, NotAStudentError
from kafe.payments import CardPayment, CashPayment, PaymentMethod, StudentCardPayment


def test_payment_method_is_abstract():
    with pytest.raises(TypeError):
        PaymentMethod()  # soyut sınıftan nesne oluşturulamaz


def test_cash_payment_gives_change(guest):
    receipt = CashPayment(given=100).pay(65.0, guest)

    assert receipt.method == "Nakit"
    assert receipt.amount == 65.0
    assert receipt.change == 35.0


def test_cash_payment_rejects_too_little_money(guest):
    with pytest.raises(InsufficientCashError, match="15.00 TL eksik"):
        CashPayment(given=50).pay(65.0, guest)


@pytest.mark.skip(reason="K1 görevi")
def test_card_payment(guest):
    receipt = CardPayment().pay(65.0, guest)

    assert receipt.method == "Kart"
    assert receipt.amount == 65.0
    assert receipt.change == 0.0


@pytest.mark.skip(reason="K2 görevi")
def test_student_card_gives_ten_percent_discount(student):
    receipt = StudentCardPayment().pay(65.0, student)

    assert receipt.method == "Öğrenci kartı"
    assert receipt.amount == 58.5
    assert receipt.note == "%10 öğrenci indirimi"


@pytest.mark.skip(reason="K2 görevi")
def test_student_card_rejects_non_students(guest):
    with pytest.raises(NotAStudentError):
        StudentCardPayment().pay(65.0, guest)
