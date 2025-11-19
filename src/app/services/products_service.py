from typing import List

from sqlalchemy.orm import Session

from src.app.dto.products_dto import ProductCreate
from src.app.models.products import Product


def get_all_products(db: Session) -> List[Product]:
    return db.query(Product).all()


def create_product(db: Session, product_data: ProductCreate) -> Product:
    new_product = Product(**product_data.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product