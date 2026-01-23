from fastapi import FastAPI
from .database import engine, Base
from .routes import router

# Создаём таблицы
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bar Inventory Tracker API", version="1.0")

# Подключаем роуты
app.include_router(router)

@app.get("/")
def root():
    return {"message": "Welcome to Bar Inventory Tracker API"}
