from fastapi import FastAPI
from contextlib import asynccontextmanager
from clients_api.api.routers import clienti
from clients_api.external.database import init_db


app = FastAPI(
    title="API REST — Gestionare Clienti",
    description="Acest API REST permite gestionarea clientilor dintr-o bază de date, oferind operații CRUD complete.\nEste proiectat pentru a facilita administrarea și monitorizarea eficientă a informațiilor.",
    contact={
        "name": "Posmangiu Silviu-Andrei",
        "email": "silviu.posmangiu@student.tuiasi.ro",
    }
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Api Clienti is starting...")
    await init_db()
    yield
    print("Api Clienti is shutting down...")

app.router.lifespan_context = lifespan

app.include_router(clienti.router)


