from pydantic import BaseModel, PositiveInt, StringConstraints
from typing import Optional, Annotated

class EvenimentBase(BaseModel):
    ID_OWNER: Optional[int] = None
    nume: Annotated[str, StringConstraints(max_length=50)]
    locatie: Annotated[str, StringConstraints(max_length=50)]
    tip: Annotated[str, StringConstraints(max_length=50)]
    descriere: Annotated[str, StringConstraints(max_length=255)] | None
    numarLocuri: PositiveInt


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


