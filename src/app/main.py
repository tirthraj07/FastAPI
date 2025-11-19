from fastapi import FastAPI, HTTPException

from src.app.config.app_config import app_config
from src.app.config.database import Base, engine
from src.app.controllers import products_controller
from src.app.exceptions.handlers import http_exception_handler, product_creation_failed_handler, product_not_found_handler
from src.app.exceptions.custom_exceptions import ProductCreationFailed, ProductNotFound

app = FastAPI(
    title=app_config["app_name"],
    version=app_config["app_version"],
    description=app_config["description"]
)

Base.metadata.create_all(bind=engine)

# Add exception handlers
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(ProductCreationFailed, product_creation_failed_handler)
app.add_exception_handler(ProductNotFound, product_not_found_handler)

# Add routers
app.include_router(router=products_controller.router)