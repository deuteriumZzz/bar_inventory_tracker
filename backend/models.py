from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class Drink(Base):
    __tablename__ = "drinks"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    bottles = relationship("Bottle", back_populates="drink")

class Bottle(Base):
    __tablename__ = "bottles"
    id = Column(Integer, primary_key=True, index=True)
    drink_id = Column(Integer, ForeignKey("drinks.id"))
    volume = Column(Float)
    remaining = Column(Float)
    drink = relationship("Drink", back_populates="bottles")
    sales = relationship("Sale", back_populates="bottle")

    def __repr__(self):
        return f"<Bottle(id={self.id}, drink_id={self.drink_id}, volume={self.volume}, remaining={self.remaining})>"


class Sale(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True, index=True)
    bottle_id = Column(Integer, ForeignKey("bottles.id"))
    amount = Column(Float)  # Вылитый объём в мл
    date = Column(DateTime, default=datetime.datetime.utcnow)
    bottle = relationship("Bottle", back_populates="sales")
