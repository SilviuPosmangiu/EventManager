from pydantic import BaseModel

class JoinBase(BaseModel):
    EvenimentID: int
    numarLocuri: int


class JoinCreate(JoinBase):
    pass


class JoinOut(JoinBase):
    PachetID: int

    class Config:
        from_attributes = True


class JoinHATEOAS(JoinOut):
    links: dict[str, dict[str, str]]


class JoinResponse(BaseModel):
    join: JoinHATEOAS

    class Config:
        from_attributes = True


