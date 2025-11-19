from fastapi import HTTPException

class ProductNotFound(HTTPException):
    def __init__(self, product_id: int):
        super().__init__(
            status_code=404,
            detail=f"Product with id {product_id} not found"
        )

class ProductCreationFailed(HTTPException):
    def __init__(self):
        super().__init__(
            status_code=400,
            detail="Failed to create product"
        )
