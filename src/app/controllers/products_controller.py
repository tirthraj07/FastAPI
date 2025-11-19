from fastapi import APIRouter
from src.app.models.products import Product
from typing import List
from src.app.services import products_service

router = APIRouter()

@router.get("/products", response_model=List[Product])
def get_products() -> List[Product]:
    return products_service.get_all_products()