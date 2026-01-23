from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
import crud
import database
from typing import List

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Bar Inventory Tracker API")

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Drinks
@app.get("/drinks", response_model=List[schemas.Drink])
def read_drinks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    drinks = crud.get_drinks(db, skip=skip, limit=limit)
    return drinks

@app.post("/drinks", response_model=schemas.Drink)
def create_drink_endpoint(drink: schemas.DrinkCreate, db: Session = Depends(get_db)):
    return crud.create_drink(db, drink)

# Bottles
@app.get("/bottles", response_model=List[schemas.Bottle])
def read_bottles(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    bottles = crud.get_bottles(db, skip=skip, limit=limit)
    return bottles

@app.post("/bottles", response_model=schemas.Bottle)
def create_bottle_endpoint(bottle: schemas.BottleCreate, db: Session = Depends(get_db)):
    return crud.create_bottle(db, bottle)

# Sales
@app.get("/sales", response_model=List[schemas.Sale])
def read_sales(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    sales = crud.get_sales(db, skip=skip, limit=limit)
    return sales

@app.post("/sales", response_model=schemas.Sale)
def create_sale_endpoint(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    return crud.create_sale(db, sale)
