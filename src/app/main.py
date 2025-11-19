from fastapi import FastAPI
from src.app.controllers import products_controller

app = FastAPI()

app.include_router(
    router=products_controller.router,
    prefix="/api/v1"
)