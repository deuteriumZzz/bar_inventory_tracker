from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import schemas, crud, database
from typing import List

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Напитки
@router.post("/drinks/", response_model=schemas.Drink)
def create_drink(drink: schemas.DrinkCreate, db: Session = Depends(get_db)):
    return crud.create_drink(db, drink)

@router.get("/drinks/", response_model=List[schemas.Drink])
def read_drinks(db: Session = Depends(get_db)):
    return crud.get_drinks(db)

# Бутылки
@router.post("/bottles/", response_model=schemas.Bottle)
def create_bottle(bottle: schemas.BottleCreate, db: Session = Depends(get_db)):
    return crud.create_bottle(db, bottle)

@router.get("/bottles/", response_model=List[schemas.Bottle])
def read_bottles(db: Session = Depends(get_db)):
    return crud.get_bottles(db)

# Продажи
@router.post("/sales/", response_model=schemas.Sale)
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    try:
        return crud.create_sale(db, sale)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/sales/", response_model=List[schemas.Sale])
def read_sales(db: Session = Depends(get_db)):
    return crud.get_sales(db)
