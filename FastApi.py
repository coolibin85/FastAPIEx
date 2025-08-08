from fastapi import FastAPI
from pydantic import BaseModel

# Создаём экземпляр приложения
app = FastAPI()

# Модель данных для POST-запроса
class Item(BaseModel):
    name: str
    price: float
    description: str | None = None

# Пример GET-запроса
@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}

# Пример GET-запроса с параметром
@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}

# Пример POST-запроса
@app.post("/items/")
def create_item(item: Item):
    return {"message": "Item created", "item": item}

# Чтобы запустить:
# uvicorn main:app --reload
