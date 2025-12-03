from contextlib import asynccontextmanager
from fastapi import FastAPI
from events_api.api.routers import evenimente, pachete, bilete


app = FastAPI(
    title="API REST — Gestionare Evenimente",
    description="Acest API REST permite gestionarea evenimentelor, pachetelor de evenimente si a biletelor dintr-o bază de date, oferind operații CRUD complete.\nEste proiectat pentru a facilita administrarea și monitorizarea eficientă a informațiilor.",
    contact={
        "name": "Posmangiu Silviu-Andrei",
        "email": "silviu.posmangiu@student.tuiasi.ro",
    }
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Api Evenimente is starting...")
    yield
    print("Api Evenimente is shutting down...")

app.router.lifespan_context = lifespan

app.include_router(evenimente.router)
app.include_router(pachete.router)
app.include_router(bilete.router)



