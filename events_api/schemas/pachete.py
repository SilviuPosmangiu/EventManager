from typing import Annotated, Optional
from pydantic import BaseModel, PositiveInt, StringConstraints, field_validator
import html
import re

class PachetBase(BaseModel):
    ID_OWNER : Optional[int] = None
    nume : Annotated[str, StringConstraints(max_length=50)]
    locatie : Annotated[str, StringConstraints(max_length=50)]
    descriere: Annotated[str, StringConstraints(max_length=255)] | None
    numarLocuri: PositiveInt

    @field_validator('nume', 'locatie', 'descriere', mode='before')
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


class PachetCreate(PachetBase):
    pass


class PachetUpdate(PachetBase):
    pass


class PachetOut(PachetBase):
    ID: int

    class Config:
        from_attributes = True


class PachetHATEOAS(PachetOut):
    links: dict[str, dict[str, str]]


class PachetResponse(BaseModel):
    pachet: PachetHATEOAS
    
    class Config:
        from_attributes = True


class PachetListResponse(BaseModel):
    links: dict[str, dict[str, str]]
    pachete: list[PachetResponse]

    class Config:
        from_attributes = True


