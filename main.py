from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

class Signal(BaseModel):
    ticker: str
    price: float
    signal: str
    strategy: str
    risk: float

@app.post("/webhook")
def webhook(data: Signal):
    print("SEGNALE RICEVUTO")
    print(data)
    return {"status": "ok"}