from fastapi import FastAPI
from contextlib import asynccontextmanager
from auth_gateway_api.routers.auth import router as auth_router


app = FastAPI(
    title="API REST — Gateway Autentificare",
    description="Acest API REST funcționează ca un gateway pentru autentificare și autorizare, facilitând comunicarea securizată între clienți și serviciile de backend prin intermediul gRPC.",
    contact={
        "name": "Posmangiu Silviu-Andrei",
        "email": "silviu.posmangiu@student.tuiasi.ro"
    }
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Auth Gateway API is starting...")
    yield
    print("Auth Gateway API is shutting down...")

app.router.lifespan_context = lifespan

app.include_router(auth_router)


