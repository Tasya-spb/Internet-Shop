import json
from unittest.mock import mock_open, patch

import pytest

from src.products import Category, Product, load_data_from_json


def test_load_data_from_json_success():
    """Тест успешной загрузки данных из JSON."""
    # Подготавливаем фейковые данные в формате JSON
    test_data = [
        {
            "name": "Смартфоны",
            "description": "Описание",
            "products": [
                {
                    "name": "iPhone",
                    "description": "Gray",
                    "price": 100.0,
                    "quantity": 1
                }
            ]
        }
    ]
    json_data = json.dumps(test_data)

    # Патчим open, чтобы не читать настоящий файл, и os.path.exists
    with patch("builtins.open", mock_open(read_data=json_data)):
        with patch("os.path.exists", return_value=True):
            # Сбрасываем счетчики для чистоты
            Category.category_count = 0
            Category.product_count = 0

            result = load_data_from_json("fake.json")

            assert len(result) == 1
            assert result[0].name == "Смартфоны"
            assert Category.category_count == 1
            assert Category.product_count == 1


def test_load_data_from_json_file_not_found():
    """Тест случая, когда файл не существует."""
    with patch("os.path.exists", return_value=False):
        result = load_data_from_json("missing.json")
        assert result == []


def test_load_data_from_json_invalid_data():
    """Тест ошибки при чтении JSON (например, битый файл)."""
    with patch("builtins.open", mock_open(read_data="invalid json")):
        with patch("os.path.exists", return_value=True):
            result = load_data_from_json("bad.json")
            assert result == []


@pytest.fixture
def product_iphone():
    """Фикстура для создания объекта товара."""
    return Product(
        "Iphone 15", "512GB, Gray space", 210000.0, 8
    )


@pytest.fixture
def product_samsung():
    """Фикстура для создания второго объекта товара."""
    return Product(
        "Samsung Galaxy S23 Ultra", "256GB, Серый", 180000.0, 5
    )


def test_product_init(product_iphone):
    """Проверка корректности инициализации объекта Product."""
    assert product_iphone.name == "Iphone 15"
    assert product_iphone.description == "512GB, Gray space"
    assert product_iphone.price == 210000.0
    assert product_iphone.quantity == 8


def test_category_init(product_iphone, product_samsung):
    """Проверка корректности инициализации объекта Category."""
    category = Category(
        "Смартфоны",
        "Описание категории",
        [product_iphone, product_samsung]
    )
    assert category.name == "Смартфоны"
    assert category.description == "Описание категории"
    assert len(category.products) == 2
    assert category.products[0].name == "Iphone 15"


def test_category_counts():
    """
    Проверка подсчета количества категорий и количества продуктов
    через атрибуты класса.
    """
    # Сбрасываем счетчики перед тестом для точности
    Category.category_count = 0
    Category.product_count = 0

    p1 = Product("p1", "d", 100.0, 1)
    p2 = Product("p2", "d", 200.0, 2)
    p3 = Product("p3", "d", 300.0, 3)

    cat1 = Category("Категория 1", "Описание", [p1, p2])

    # Проверяем счетчики после первой категории
    assert Category.category_count == 1
    assert Category.product_count == 2
    assert cat1.name == "Категория 1"

    cat2 = Category("Категория 2", "Описание", [p3])

    # Проверяем счетчики после второй категории
    assert Category.category_count == 2
    assert Category.product_count == 3
    assert cat2.name == "Категория 2"
