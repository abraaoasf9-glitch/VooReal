from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import json

app = FastAPI(title="VooReal")

def calcular_desconto(preco_original, preco_atual):
    return round(100 - (preco_atual / preco_original * 100))

@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html", "r", encoding="utf-8") as f:
        return f.read()

@app.get("/ofertas")
def ofertas():
    with open("ofertas.json", "r", encoding="utf-8") as f:
        ofertas = json.load(f)

    ofertas_validas = []

    for oferta in ofertas:
        desconto = calcular_desconto(
            oferta["preco_original"],
            oferta["preco_atual"]
        )

        if 50 <= desconto <= 90:
            oferta["desconto"] = f"{desconto}%"
            ofertas_validas.append(oferta)

    return ofertas_validas
