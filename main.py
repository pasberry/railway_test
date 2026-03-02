from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI(title="Test App", version="1.0.0")


class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    quantity: int | None = None


@app.get("/")
def read_root():
    return {"message": "Hello from FastAPI on Railway!", "status": "ok"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/items")
def get_items():
    return [
        {"id": 1, "name": "Item 1", "price": 10.0},
        {"id": 2, "name": "Item 2", "price": 20.0},
    ]


@app.post("/api/items")
def create_item(item: Item):
    return {
        "id": 3,
        "name": item.name,
        "description": item.description,
        "price": item.price,
        "quantity": item.quantity,
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
