from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from . import crud, models, schemas
from .database import get_db

router = APIRouter()

@router.get("/drinks/", response_model=list[schemas.Drink])
def read_drinks(db: Session = Depends(get_db)):
    return crud.get_drinks(db)

@router.post("/drinks/", response_model=schemas.Drink)
def create_drink(drink: schemas.DrinkCreate, db: Session = Depends(get_db)):
    return crud.create_drink(db, drink)

@router.get("/bottles/", response_model=list[schemas.Bottle])
def read_bottles(db: Session = Depends(get_db)):
    return crud.get_bottles(db)

@router.post("/bottles/", response_model=schemas.Bottle)
def create_bottle(bottle: schemas.BottleCreate, db: Session = Depends(get_db)):
    return crud.create_bottle(db, bottle)

@router.get("/sales/", response_model=list[schemas.Sale])
def read_sales(db: Session = Depends(get_db)):
    return crud.get_sales(db)

@router.post("/sales/", response_model=schemas.Sale)
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    bottle = db.query(models.Bottle).filter(models.Bottle.id == sale.bottle_id).first()
    if not bottle or bottle.remaining < sale.amount:
        raise HTTPException(status_code=400, detail="Insufficient remaining volume")
    return crud.create_sale(db, sale)

@router.get("/balance/")
def get_balance(db: Session = Depends(get_db)):
    return crud.calculate_balance(db)
