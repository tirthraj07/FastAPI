from fastapi import FastAPI, HTTPException, Depends
from contextlib import asynccontextmanager
from functools import partial
from fastapi.security import HTTPBearer

from src.app.config.app_config import app_config
from src.app.config.database import Base, engine
from src.app.controllers import products_controller
from src.app.exceptions.handlers import http_exception_handler, product_creation_failed_handler, product_not_found_handler
from src.app.exceptions.custom_exceptions import ProductCreationFailed, ProductNotFound
from src.app.config.logger_config import configure_logger
from src.app.filters.dependencies.rate_limiter import rate_limiter
from src.app.filters.middleware.request_id_middleware import request_id_middleware
from src.app.filters.middleware.logging_middleware import logging_middleware
from src.app.filters.middleware.security_headers_middleware import security_headers_middleware
from src.app.filters.middleware.auth_middleware import auth_middleware

# Initialize logger BEFORE FastAPI starts
logger = configure_logger()


@asynccontextmanager
async def app_lifespan(app: FastAPI):
    logger.info("Starting FastAPI application")
    logger.info(f"App name: {app_config['app_name']}")
    logger.info(f"App version: {app_config['app_version']}")
    logger.info(f"App description: {app_config['description']}")
    logger.info(f"Database URL: {app_config['database_url']}")
    logger.info(f"Logger config: {app_config.get('logger', {})}")
    logger.info("Application started successfully")
    yield

security = HTTPBearer()
app = FastAPI(
    title=app_config["app_name"],
    version=app_config["app_version"],
    description=app_config["description"],
    lifespan=app_lifespan,
    dependencies=[Depends(partial(rate_limiter))],
    swagger_ui_parameters={"persistAuthorization": True}
)

Base.metadata.create_all(bind=engine)

# Add exception handlers
app.add_exception_handler(HTTPException, http_exception_handler)
app.add_exception_handler(ProductCreationFailed, product_creation_failed_handler)
app.add_exception_handler(ProductNotFound, product_not_found_handler)

# Add middleware
# app.middleware("http")(security_headers_middleware)
app.middleware("http")(request_id_middleware)
app.middleware("http")(logging_middleware)
app.middleware("http")(auth_middleware)

# Add routers
app.include_router(router=products_controller.router)

# Log app startup now handled by lifespan manager