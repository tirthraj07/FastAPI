from typing import List, Optional
from sqlalchemy.orm import Session

from src.app.dto.products_dto import ProductCreate
from src.app.models.products import Product


def get_all_products(db: Session) -> List[Product]:
    return db.query(Product).all()

def get_all_products_by_name(db: Session, name: str) -> List[Product]:
    return db.query(Product).filter(Product.name == name).all()

def create_product(db: Session, product_data: ProductCreate) -> Optional[Product]:
    try:
        new_product = Product(**product_data.model_dump())
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return new_product
    except Exception as e:
        print(f"Error creating product: {e}")
        db.rollback()
        return None

def get_product(db: Session, product_id: int) -> Optional[Product]:
    return db.query(Product).filter(Product.id == product_id).first()

def update_product(db: Session, product_id: int, product_data: ProductCreate) -> Optional[Product]:
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    
    for field, value in product_data.model_dump().items():
        setattr(product, field, value)
    
    db.commit()
    db.refresh(product)
    return product

def delete_product(db: Session, product_id: int) -> Optional[Product]:
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        return None
    db.delete(product)
    db.commit()
    return product