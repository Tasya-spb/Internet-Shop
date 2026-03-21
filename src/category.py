from __future__ import annotations  # Позволяет использовать Product

# до его полного определения
from src.product import Product


class Category:
    """Класс для представления категории товаров"""
    name: str
    description: str
    products: list

    # Атрибуты класса для хранения общей статистики
    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list[Product]):
        self.name = name
        self.description = description
        self.products = products

        # Увеличиваем счетчик категорий при создании нового объекта
        Category.category_count += 1

        # Увеличиваем счетчик уникальных товаров в категориях
        # Мы считаем количество элементов в списке products
        Category.product_count += len(self.products)
