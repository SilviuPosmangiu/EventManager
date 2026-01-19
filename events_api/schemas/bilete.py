from pydantic import BaseModel, field_validator
from typing import Optional
import html
import re

class BiletBase(BaseModel):
    PachetID: Optional[int] = None
    EvenimentID: Optional[int] = None


class BiletCreate(BiletBase):
    pass


class BiletUpdate(BiletBase):
    pass


class BiletOut(BiletBase):
    COD: str

    @field_validator('COD', mode='before')
    @classmethod
    def sanitize_xss(cls, value):
        if value is None or not isinstance(value, str):
            return value
        
        value = re.sub(r'<script[^>]*>.*?</script>', '', value, flags=re.IGNORECASE | re.DOTALL)
        value = re.sub(r'<iframe[^>]*>.*?</iframe>', '', value, flags=re.IGNORECASE | re.DOTALL)
        value = re.sub(r'on\w+\s*=', '', value, flags=re.IGNORECASE)
        value = html.escape(value)
        return value.strip()

    class Config:
        from_attributes = True


class BiletHATEOAS(BiletOut):
    links: dict[str, dict[str, str]]


class BiletResponse(BaseModel):
    bilet: BiletHATEOAS

    class Config:
        from_attributes = True


class BiletListResponse(BaseModel):
    links: dict[str, dict[str, str]]
    bilete: list[BiletResponse]

    class Config:
        from_attributes = True




