from pydantic import BaseModel
from typing import Optional
import datetime

class DrinkBase(BaseModel):
    name: str
    category: Optional[str] = None

class DrinkCreate(DrinkBase):
    pass

class Drink(DrinkBase):
    id: int
    created_at: Optional[datetime.datetime] = None

    class Config:
        from_attributes = True

class BottleBase(BaseModel):
    drink_id: int
    volume: float
    remaining: float = 0.0

class BottleCreate(BottleBase):
    pass

class Bottle(BottleBase):
    id: int
    purchased_at: Optional[datetime.datetime] = None
    updated_at: Optional[datetime.datetime] = None

    class Config:
        from_attributes = True

class SaleBase(BaseModel):
    bottle_id: int
    amount: float

class SaleCreate(SaleBase):
    pass

class Sale(SaleBase):
    id: int
    date: Optional[datetime.datetime] = None

    class Config:
        from_attributes = True
