from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from src.app.config.database import get_db
from src.app.dto.products_dto import ProductCreate, ProductRead
from src.app.services import products_service

router = APIRouter()


@router.get("/products", response_model=List[ProductRead])
def get_all_products(name:Optional[str] = None, db: Session = Depends(get_db)) -> List[ProductRead]:
    if name:
        return products_service.get_all_products_by_name(db, name)
    return products_service.get_all_products(db)


@router.post("/products", response_model=ProductRead)
def create_product(product: ProductCreate, db: Session = Depends(get_db)) -> ProductRead:
    new_product = products_service.create_product(db, product)
    if new_product:
        return new_product
    raise HTTPException(status_code=400, detail="Failed to create product")

@router.get("/products/{product_id}", response_model=ProductRead)
def get_product(product_id: int, db: Session = Depends(get_db)) -> ProductRead:
    product = products_service.get_product(db, product_id)
    if product:
        return product
    raise HTTPException(status_code=404, detail="Product not found")

@router.put("/products/{product_id}", response_model=ProductRead)
def update_product(product_id: int, product: ProductCreate, db: Session = Depends(get_db)) -> ProductRead:
    updated_product = products_service.update_product(db, product_id, product)
    if updated_product:
        return updated_product
    raise HTTPException(status_code=404, detail="Product not found")

@router.delete("/products/{product_id}", response_model=ProductRead)
def delete_product(product_id: int, db: Session = Depends(get_db)) -> ProductRead:
    deleted_product = products_service.delete_product(db, product_id)
    if deleted_product:
        return deleted_product
    raise HTTPException(status_code=404, detail="Product not found")