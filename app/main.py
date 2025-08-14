from fastapi import FastAPI, HTTPException

app = FastAPI(title="Demo FastAPI Jenkins", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Hello, World"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/sum")
def sum_numbers(a: int, b: int):
    return {"result": a + b}

@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id <= 0:
        raise HTTPException(status_code=400, detail="item_id debe ser > 0")
    return {"id": item_id, "name": f"item-{item_id}"}
