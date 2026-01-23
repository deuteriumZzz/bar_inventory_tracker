from sqlalchemy.orm import Session
from . import models, schemas
from sqlalchemy.orm import joinedload

# Напитки
def create_drink(db: Session, drink: schemas.DrinkCreate):
    db_drink = models.Drink(name=drink.name)
    db.add(db_drink)
    db.commit()
    db.refresh(db_drink)
    return db_drink

def get_drinks(db: Session):
    return db.query(models.Drink).all()

# Бутылки
def create_bottle(db: Session, bottle: schemas.BottleCreate):
    db_bottle = models.Bottle(
        drink_id=bottle.drink_id,
        volume=bottle.volume,
        remaining=bottle.volume
    )
    db.add(db_bottle)
    db.commit()
    db.refresh(db_bottle)
    return db_bottle

def get_bottles(db: Session):
    return db.query(models.Bottle).options(joinedload(models.Bottle.drink)).all()

# Продажи
def create_sale(db: Session, sale: schemas.SaleCreate):
    # Сначала получаем бутылку
    bottle = db.query(models.Bottle).filter(models.Bottle.id == sale.bottle_id).first()
    if not bottle:
        raise ValueError("Бутылка не найдена")
    if sale.amount > bottle.remaining:
        raise ValueError("Продано больше, чем осталось")

    # Обновляем остаток
    bottle.remaining -= sale.amount
    db.add(bottle)

    # Создаём запись продажи
    from datetime import datetime
    db_sale = models.Sale(
        bottle_id=sale.bottle_id,
        amount=sale.amount,
        date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale

def get_sales(db: Session):
    return db.query(models.Sale).all()
