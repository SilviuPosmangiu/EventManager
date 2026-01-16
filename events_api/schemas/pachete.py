from typing import Optional
from pydantic import BaseModel, PositiveInt, constr

class PachetBase(BaseModel):
    ID_OWNER : Optional[int] = None
    nume : constr(max_length=50)
    locatie : constr(max_length=50)
    descriere: constr(max_length=255) | None
    numarLocuri: PositiveInt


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


