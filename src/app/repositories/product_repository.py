from src.app.models.products import Product
from typing import List

products = [
    Product(
        id=1, 
        name="Phone", 
        description="A smartphone", 
        price=699.99, 
        quantity=30
    ),
    Product(
        id=2, 
        name="Laptop", 
        description="A powerful Laptop", 
        price=999.99, 
        quantity=10
    ),
    Product(
        id=3, 
        name="Pen", 
        description="A blue ink pen", 
        price=1.99, 
        quantity=100
    ),
    Product(
        id=4, 
        name="Table", 
        description="A wooden table", 
        price=199.99, 
        quantity=20
    )
]


def get_all_products() -> List[Product]:
    return products