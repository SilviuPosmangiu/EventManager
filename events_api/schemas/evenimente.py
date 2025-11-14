from pydantic import BaseModel, PositiveInt, constr

class EvenimentBase(BaseModel):
    ID_OWNER: int 
    nume: constr(max_length=50)
    locatie: constr(max_length=50)
    tip: constr(max_length=50)
    descriere: constr(max_length=255) | None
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


