from pydantic import BaseModel

class EvenimentBase(BaseModel):
    ID_OWNER: int 
    nume: str
    locatie: str
    tip: str
    descriere: str | None
    numarLocuri: int 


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


