from fastapi import FastAPI
from app.api.routers import evenimente

app = FastAPI()
app.include_router(evenimente.router)



