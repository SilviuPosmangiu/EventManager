from beanie import Document
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from bson import ObjectId


class Client(Document):
    email: EmailStr

    prenume: Optional[str] = None
    nume: Optional[str] = None

    prenume_public: bool = False
    nume_public: bool = False

    social_links: Optional[dict[str, str]] = {}
    social_public: bool = False

    bilete: Optional[List[str]] = []

    class Settings:
        name = "clienti"

    class Config:
        json_encoders = {
            ObjectId: str
        }
