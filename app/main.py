from fastapi import FastAPI, HTTPException
import threading
import time


app = FastAPI(title="Demo FastAPI Jenkins", version="1.0.0")

# Variable global para guardar el estado de la última actualización
last_update_status = {"last_update": None, "message": "No actualizada aún"}

def periodic_update(interval: int = 30):
    """
    Función que se ejecuta cada 'interval' segundos en segundo plano.
    Actualiza la variable global con la hora y mensaje.
    """
    import datetime
    global last_update_status
    while True:
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        last_update_status["last_update"] = now
        last_update_status["message"] = f"Actualización periódica ejecutada a las {now}"
        print(last_update_status["message"])
        time.sleep(interval)

def start_background_task():
    thread = threading.Thread(target=periodic_update, args=(30,), daemon=True)
    thread.start()

start_background_task()

@app.get("/")
def root():
    return {"message": "Hello, World"}


# Endpoint para consultar el estado de la última actualización periódica
@app.get("/update-status")
def update_status():
    return last_update_status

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
