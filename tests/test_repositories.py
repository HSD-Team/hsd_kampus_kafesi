"""Repository testleri. Bellek testleri açıktır; JSON testleri (K4) skip ile kapalıdır."""

import json
from pathlib import Path

import pytest

from kafe.errors import MenuItemNotFoundError
from kafe.models import MenuItem
from kafe.repositories import InMemoryMenuRepository, JsonMenuRepository
from tests.sample_data import SIMIT, TEA

MENU_FILE = Path(__file__).parent.parent / "data" / "menu.json"


def test_in_memory_repository():
    menu = InMemoryMenuRepository([TEA, SIMIT])

    assert menu.list_items() == [TEA, SIMIT]
    assert menu.get(6) == SIMIT
    with pytest.raises(MenuItemNotFoundError):
        menu.get(99)


def test_menu_file_is_valid_json():
    rows = json.loads(MENU_FILE.read_text(encoding="utf-8"))
    assert len(rows) == 10
    assert {"id", "name", "price", "category"} == set(rows[0])


@pytest.mark.skip(reason="K4 görevi")
def test_json_repository_reads_items(tmp_path):
    path = tmp_path / "menu.json"
    path.write_text(
        '[{"id": 1, "name": "Çay", "price": 15.0, "category": "içecek"},'
        ' {"id": 7, "name": "Poğaça", "price": 25.0, "category": "yiyecek"}]',
        encoding="utf-8",
    )
    menu = JsonMenuRepository(path)

    assert menu.list_items() == [
        MenuItem(1, "Çay", 15.0, "içecek"),
        MenuItem(7, "Poğaça", 25.0, "yiyecek"),
    ]
    assert menu.get(7).name == "Poğaça"


@pytest.mark.skip(reason="K4 görevi")
def test_json_repository_unknown_item_and_real_menu_file():
    menu = JsonMenuRepository(MENU_FILE)

    assert len(menu.list_items()) == 10
    with pytest.raises(MenuItemNotFoundError):
        menu.get(99)
