"""Menüyü getiren sınıflar.

MenuRepository soyut bir sınıftır. Kafe, menünün bellekten mi dosyadan mı (ileride
veritabanından mı) geldiğini bilmez; yalnızca list_items() ve get() çağırır.
Bu ayrıma "repository deseni" denir; FastAPI haftalarında da aynısını kullanacağız.
"""

import json  # K4'te kullanacaksınız  # noqa: F401
from abc import ABC, abstractmethod
from pathlib import Path

from kafe.errors import MenuItemNotFoundError
from kafe.models import MenuItem


class MenuRepository(ABC):
    """Menüyü getiren her sınıfın ortak kalıbı."""

    @abstractmethod
    def list_items(self) -> list[MenuItem]:
        """Menüdeki bütün ürünleri döndürür."""

    @abstractmethod
    def get(self, item_id: int) -> MenuItem:
        """Ürünü id'siyle döndürür; yoksa MenuItemNotFoundError fırlatır."""


class InMemoryMenuRepository(MenuRepository):
    """Menüyü bellekteki bir listeden verir. Hazır örnek; testlerde de kullanılır."""

    def __init__(self, items: list[MenuItem]) -> None:
        self._items = list(items)

    def list_items(self) -> list[MenuItem]:
        return list(self._items)

    def get(self, item_id: int) -> MenuItem:
        for item in self._items:
            if item.id == item_id:
                return item
        raise MenuItemNotFoundError(item_id)


class JsonMenuRepository(MenuRepository):
    """Menüyü bir JSON dosyasından (data/menu.json) okur."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def list_items(self) -> list[MenuItem]:
        # TODO(K4) · Orta: Menüyü JSON dosyasından okumak
        # Ne yapacaksınız: Dosyadaki her kaydı bir MenuItem nesnesine çevirip listeyi döndürün.
        # Adımlar:
        #   1) with open(self.path, encoding="utf-8") as file:  rows = json.load(file)
        #   2) rows bir sözlük listesidir: [{"id": 1, "name": "Çay", ...}, ...]
        #      Her sözlükten bir MenuItem oluşturun. Kısa yol: MenuItem(**row)
        #   3) Listeyi döndürün.
        # Bitti mi?: tests/test_repositories.py → test_json_repository_* testleri skip'siz geçer.
        return []

    def get(self, item_id: int) -> MenuItem:
        # TODO(K4): list_items() içinde id'si eşleşen ürünü döndürün;
        # bulamazsanız raise MenuItemNotFoundError(item_id). InMemoryMenuRepository.get'e bakın.
        raise MenuItemNotFoundError(item_id)
