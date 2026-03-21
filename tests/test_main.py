import json
import os
import pytest
from unittest.mock import patch, mock_open
from src.product import Product
from src.category import Category


def load_data_from_json(file_path):
    """Загрузка данных из JSON."""
    if not os.path.exists(file_path):
        return []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        categories = []
        for cat_data in data:
            products = [Product(**p) for p in cat_data['products']]
            categories.append(Category(
                cat_data['name'], cat_data['description'], products
            ))
        return categories
    except (json.JSONDecodeError, KeyError):
        return []


def test_load_data_from_json_success():
    """Тест успешной загрузки данных."""
    test_data = [{
        "name": "Смартфоны",
        "description": "Описание",
        "products": [{"name": "iPhone", "description": "Gray",
                      "price": 100.0, "quantity": 1}]
    }]
    json_data = json.dumps(test_data)

    with patch("builtins.open", mock_open(read_data=json_data)):
        with patch("os.path.exists", return_value=True):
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
    return Product("Iphone 15", "512GB, Gray space", 210000.0, 8)


@pytest.fixture
def product_samsung():
    return Product("Samsung Galaxy S23 Ultra", "256GB, Серый", 180000.0, 5)


def test_product_init(product_iphone):
    assert product_iphone.name == "Iphone 15"
    assert product_iphone.price == 210000.0


def test_category_init(product_iphone, product_samsung):
    category = Category(
        "Смартфоны", "Описание", [product_iphone, product_samsung]
    )
    assert category.name == "Смартфоны"
    assert len(category.products) == 2


def test_category_counts():
    Category.category_count = 0
    Category.product_count = 0
    p1 = Product("p1", "d", 100.0, 1)
    p2 = Product("p2", "d", 200.0, 2)
    Category("Категория 1", "Описание", [p1, p2])
    assert Category.category_count == 1
    assert Category.product_count == 2
