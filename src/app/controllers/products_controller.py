from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from src.app.config.database import get_db
from src.app.dto.products_dto import ProductCreate, ProductRead
from src.app.services import products_service

router = APIRouter()


@router.get("/products", response_model=List[ProductRead])
def get_products(db: Session = Depends(get_db)) -> List[ProductRead]:
    return products_service.get_all_products(db)


@router.post("/products", response_model=ProductRead)
def create_product(product: ProductCreate, db: Session = Depends(get_db)) -> ProductRead:
    return products_service.create_product(db, product)