from pydantic import BaseModel, EmailStr, field_validator, Field
from typing import Optional, List
import html
import re


class ClientBase(BaseModel):
    email: EmailStr
    prenume: Optional[str] = None
    nume: Optional[str] = None
    prenume_public: bool = False
    nume_public: bool = False
    social_links: Optional[dict[str, str]] = {}
    social_public: bool = False

    @field_validator('prenume', 'nume', mode='before')
    @classmethod
    def sanitize_xss(cls, value):
        if value is None:
            return value
        if not isinstance(value, str):
            return value
        
        value = re.sub(r'<script[^>]*>.*?</script>', '', value, flags=re.IGNORECASE | re.DOTALL)
        value = re.sub(r'<iframe[^>]*>.*?</iframe>', '', value, flags=re.IGNORECASE | re.DOTALL)
        value = re.sub(r'on\w+\s*=', '', value, flags=re.IGNORECASE)
        value = html.escape(value)
        return value.strip()


class ClientCreate(ClientBase):
    pass


class ClientUpdate(ClientBase):
    pass


class ClientOut(ClientBase):
    id: str = Field(serialization_alias="_id")

    class Config:
        from_attributes = True
        populate_by_name = True


class ClientHATEOAS(ClientOut):
    links: dict[str, dict[str, str]]


class ClientResponse(BaseModel):
    client: ClientHATEOAS
    
    class Config:
        from_attributes = True


class ClientListResponse(BaseModel):
    links: dict[str, dict[str, str]]
    clients: list[ClientResponse]

    class Config:
        from_attributes = True
