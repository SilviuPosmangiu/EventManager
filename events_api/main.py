from fastapi import FastAPI
from events_api.api.routers import evenimente, pachete, bilete


app = FastAPI(
    title="API REST — Gestionare Evenimente",
    description="Acest API REST permite gestionarea evenimentelor, utilizatorilor și locațiilor dintr-o bază de date, oferind operații CRUD complete.\nEste proiectat pentru a facilita administrarea și monitorizarea eficientă a informațiilor.",
    contact={
        "name": "Posmangiu Silviu-Andrei",
        "email": "silviu.posmangiu@student.tuiasi.ro",
    }
)

app.include_router(evenimente.router)
app.include_router(pachete.router)
app.include_router(bilete.router)



