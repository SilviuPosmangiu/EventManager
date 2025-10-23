from pydantic import BaseModel

class EvenimenteSchema(BaseModel):
    ID: int
    ID_OWNER: int | None
    nume: str
    locatie: str
    descriere: str | None
    numarLocuri: int | None
    
    class Config:
        orm_mode = True
