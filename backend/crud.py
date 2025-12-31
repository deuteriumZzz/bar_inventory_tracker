from sqlalchemy.orm import Session
from . import models, schemas

def get_drinks(db: Session):
    return db.query(models.Drink).all()

def create_drink(db: Session, drink: schemas.DrinkCreate):
    db_drink = models.Drink(name=drink.name)
    db.add(db_drink)
    db.commit()
    db.refresh(db_drink)
    return db_drink

def get_bottles(db: Session):
    return db.query(models.Bottle).all()

def create_bottle(db: Session, bottle: schemas.BottleCreate):
    db_bottle = models.Bottle(**bottle.dict())
    db.add(db_bottle)
    db.commit()
    db.refresh(db_bottle)
    return db_bottle

def update_bottle_remaining(db: Session, bottle_id: int, amount: float):
    bottle = db.query(models.Bottle).filter(models.Bottle.id == bottle_id).first()
    if bottle:
        bottle.remaining -= amount
        db.commit()
        return bottle

def get_sales(db: Session):
    return db.query(models.Sale).all()

def create_sale(db: Session, sale: schemas.SaleCreate):
    db_sale = models.Sale(**sale.dict())
    update_bottle_remaining(db, sale.bottle_id, sale.amount)
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def calculate_balance(db: Session):
    sales = db.query(models.Sale).all()
    bottles = db.query(models.Bottle).all()
    total_sold = sum(s.amount for s in sales)
    total_used = sum(b.volume - b.remaining for b in bottles)
    balance = total_sold - total_used
    return {"total_sold": total_sold, "total_used": total_used, "balance": balance}
