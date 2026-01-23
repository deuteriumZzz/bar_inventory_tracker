from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base
import datetime

class Drink(Base):
    __tablename__ = "drinks"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    category = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    bottles = relationship("Bottle", back_populates="drink")

class Bottle(Base):
    __tablename__ = "bottles"

    id = Column(Integer, primary_key=True, index=True)
    drink_id = Column(Integer, ForeignKey("drinks.id"))
    volume = Column(Float)  # Объем в мл
    remaining = Column(Float, default=0.0)  # Остаток в мл
    purchased_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    drink = relationship("Drink", back_populates="bottles")
    sales = relationship("Sale", back_populates="bottle")

class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    bottle_id = Column(Integer, ForeignKey("bottles.id"))
    amount = Column(Float)  # Объем проданного в мл
    date = Column(DateTime, default=datetime.datetime.utcnow)

    bottle = relationship("Bottle", back_populates="sales")
