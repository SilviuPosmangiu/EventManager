from pydantic import BaseModel

class PachetBase(BaseModel):
    ID_OWNER : int
    nume : str
    locatie : str
    descriere: str | None
    numarLocuri: int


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


