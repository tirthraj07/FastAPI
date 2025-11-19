from sqlalchemy import Column, Integer, String, Float
from src.app.config.database import Base

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), index=True, nullable=False)
    description = Column(String(1024), nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)
