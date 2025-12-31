from pydantic import BaseModel
from typing import Optional

class DrinkCreate(BaseModel):
    name: str

class BottleCreate(BaseModel):
    drink_id: int
    volume: float

class SaleCreate(BaseModel):
    bottle_id: int
    amount: float

class Drink(BottleCreate):
    id: int

class Bottle(DrinkCreate):
    id: int
    remaining: float

class Sale(SaleCreate):
    id: int
    date: Optional[str]
