from src.app.models.products import Product
from src.app.repositories import product_repository
from typing import List


def get_all_products() -> List[Product]:
    return product_repository.get_all_products()