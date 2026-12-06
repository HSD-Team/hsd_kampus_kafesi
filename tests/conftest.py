"""Ortak test nesneleri (fixture). pytest bunları test fonksiyonuna adıyla verir."""

import pytest

from kafe.models import Customer


@pytest.fixture
def student() -> Customer:
    return Customer("Şeyma", is_student=True)


@pytest.fixture
def guest() -> Customer:
    return Customer("Ali")
