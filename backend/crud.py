from sqlalchemy.orm import Session
from backend import models, schemas

# Drinks
def get_drink(db: Session, drink_id: int):
    return db.query(models.Drink).filter(models.Drink.id == drink_id).first()

def get_drinks(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Drink).offset(skip).limit(limit).all()

def create_drink(db: Session, drink: schemas.DrinkCreate):
    db_drink = models.Drink(**drink.dict())
    db.add(db_drink)
    db.commit()
    db.refresh(db_drink)
    return db_drink

# Bottles
def get_bottle(db: Session, bottle_id: int):
    return db.query(models.Bottle).filter(models.Bottle.id == bottle_id).first()

def get_bottles(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Bottle).offset(skip).limit(limit).all()

def create_bottle(db: Session, bottle: schemas.BottleCreate):
    db_bottle = models.Bottle(**bottle.dict())
    db.add(db_bottle)
    db.commit()
    db.refresh(db_bottle)
    return db_bottle

def update_bottle_remaining(db: Session, bottle_id: int, remaining: float):
    db_bottle = get_bottle(db, bottle_id)
    if db_bottle:
        db_bottle.remaining = remaining
        db.commit()
        db.refresh(db_bottle)
    return db_bottle

# Sales
def get_sale(db: Session, sale_id: int):
    return db.query(models.Sale).filter(models.Sale.id == sale_id).first()

def get_sales(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Sale).offset(skip).limit(limit).all()

def create_sale(db: Session, sale: schemas.SaleCreate):
    db_sale = models.Sale(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)

    # Уменьшаем остаток в бутылке
    bottle = get_bottle(db, sale.bottle_id)
    if bottle:
        new_remaining = bottle.remaining - sale.amount
        if new_remaining < 0:
            new_remaining = 0
        update_bottle_remaining(db, bottle.id, new_remaining)

    return db_sale
