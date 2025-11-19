from fastapi import FastAPI

from src.app.config.app_config import app_config
from src.app.config.database import Base, engine
from src.app.controllers import products_controller

app = FastAPI(
    title=app_config.app_name,
    version=app_config.app_version,
    description=app_config.app_description
)

Base.metadata.create_all(bind=engine)

app.include_router(
    router=products_controller.router,
    prefix="/api/v1"
)