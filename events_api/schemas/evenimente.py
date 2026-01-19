from pydantic import BaseModel, PositiveInt, StringConstraints, field_validator
from typing import Optional, Annotated
import html
import re

class EvenimentBase(BaseModel):
    ID_OWNER: Optional[int] = None
    nume: Annotated[str, StringConstraints(max_length=50)]
    locatie: Annotated[str, StringConstraints(max_length=50)]
    tip: Annotated[str, StringConstraints(max_length=50)]
    descriere: Annotated[str, StringConstraints(max_length=255)] | None
    numarLocuri: PositiveInt

    @field_validator('nume', 'locatie', 'tip', 'descriere', mode='before')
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


class EvenimentCreate(EvenimentBase):
    pass


class EvenimentUpdate(EvenimentBase):
    pass


class EvenimentOut(EvenimentBase):
    ID: int

    class Config:
        from_attributes = True


class EvenimentHATEOAS(EvenimentOut):
    links: dict[str, dict[str, str]]


class EvenimentResponse(BaseModel):
    eveniment: EvenimentHATEOAS
    
    class Config:
        from_attributes = True


class EvenimentListResponse(BaseModel):
    links: dict[str, dict[str, str]]
    evenimente: list[EvenimentResponse]

    class Config:
        from_attributes = True


