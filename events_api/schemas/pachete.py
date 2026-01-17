from typing import Annotated, Optional
from pydantic import BaseModel, PositiveInt, StringConstraints

class PachetBase(BaseModel):
    ID_OWNER : Optional[int] = None
    nume : Annotated[str, StringConstraints(max_length=50)]
    locatie : Annotated[str, StringConstraints(max_length=50)]
    descriere: Annotated[str, StringConstraints(max_length=255)] | None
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


