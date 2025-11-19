from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from src.app.exceptions.custom_exceptions import ProductCreationFailed, ProductNotFound

# Handle built-in HTTPException
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
        },
    )

# Handle ProductCreationFailed (custom exception)
async def product_creation_failed_handler(request: Request, exc: ProductCreationFailed):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
        },
    )

# Handle ProductNotFound (custom exception)
async def product_not_found_handler(request: Request, exc: ProductNotFound):
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "error": exc.detail,
        },
    )
