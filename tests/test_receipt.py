"""K6 testi: fişin yazdırılan hâli."""

import pytest

from kafe.receipt import Receipt


@pytest.mark.skip(reason="K6 görevi")
def test_receipt_str():
    cash = Receipt(method="Nakit", amount=65.0, change=35.0)
    expected_cash = [
        "--- Kampüs Kafesi ---",
        "Ödeme: Nakit",
        "Tutar: 65.00 TL",
        "Para üstü: 35.00 TL",
    ]
    assert str(cash) == "\n".join(expected_cash)

    student = Receipt(method="Öğrenci kartı", amount=58.5, note="%10 öğrenci indirimi")
    expected_student = [
        "--- Kampüs Kafesi ---",
        "Ödeme: Öğrenci kartı",
        "Tutar: 58.50 TL",
        "Not: %10 öğrenci indirimi",
    ]
    assert str(student) == "\n".join(expected_student)
