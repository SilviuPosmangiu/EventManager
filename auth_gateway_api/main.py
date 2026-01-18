from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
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

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(auth_router)


