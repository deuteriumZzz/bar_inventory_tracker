from pydantic import BaseModel
from typing import Optional

# Напитки
class DrinkCreate(BaseModel):
    name: str

class Drink(DrinkCreate):
    id: int

# Бутылки
class BottleCreate(BaseModel):
    drink_id: int
    volume: float

class Bottle(BottleCreate):
    id: int
    remaining: float
    drink: Optional[Drink] = None  # ← Важно! Для отображения имени напитка

# Продажи
class SaleCreate(BaseModel):
    bottle_id: int
    amount: float

class Sale(SaleCreate):
    id: int
    date: Optional[str] = None
