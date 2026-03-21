import json
import os
from typing import List


class Product:
    """Класс для представления товара."""

    def __init__(self, name: str, description: str,
                 price: float, quantity: int) -> None:
        """Инициализация товара."""
        self.name = name
        self.description = description
        self.price = price
        self.quantity = quantity


class Category:
    """Класс для представления категории товаров."""

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list) -> None:
        """Инициализация категории со списком товаров."""
        self.name = name
        self.description = description
        self.products = products
        Category.category_count += 1
        Category.product_count += len(products)


def load_data_from_json(file_name: str) -> List[Category]:
    """
    Загружает данные из JSON-файла, собирая путь от корня проекта.
    """
    # Собираем путь к файлу
    current_file_path = os.path.abspath(__file__)
    src_dir = os.path.dirname(current_file_path)
    project_root = os.path.dirname(src_dir)
    file_path = os.path.join(project_root, "data", file_name)

    if not os.path.exists(file_path):
        print(f"ОШИБКА: Файл не найден: {file_path}")
        return []

    categories_list = []
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            raw_data = json.load(f)
            for cat_data in raw_data:
                # Разбиваем создание списка продуктов на части (E501)
                products = [
                    Product(p["name"], p["description"],
                            p["price"], p["quantity"])
                    for p in cat_data.get("products", [])
                ]
                new_category = Category(
                    cat_data["name"], cat_data["description"], products
                )
                categories_list.append(new_category)
    except Exception as e:
        print(f"Ошибка при чтении JSON: {e}")
        return []

    return categories_list


if __name__ == "__main__":
    my_categories = load_data_from_json("products.json")

    if my_categories:
        print(f"Успешно загружено категорий: {Category.category_count}")
        print(f"Всего товаров в базе: {Category.product_count}")
