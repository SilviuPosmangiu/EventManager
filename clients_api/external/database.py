from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
import os
from dotenv import load_dotenv

from clients_api.models.client import Client

load_dotenv()

MONGO_URL = os.getenv("DATABASE_CLIENTI_URL")

async def init_db():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client.get_default_database()

    await init_beanie(
        database=db,
        document_models=[Client]
    )

async def check_db_connection():
    client = AsyncIOMotorClient(MONGO_URL)
    db = client.get_default_database()
    try:
        await db.command("ping")
        return True
    except Exception:
        return False