from pydantic import BaseModel
from typing import Optional

class BiletBase(BaseModel):
    PachetID: Optional[int] = None
    EvenimentID: Optional[int] = None


class BiletCreate(BiletBase):
    pass


class BiletUpdate(BiletBase):
    pass


class BiletOut(BiletBase):
    COD: str

    class Config:
        from_attributes = True


class BiletHATEOAS(BiletOut):
    links: dict[str, dict[str, str]]


class BiletResponse(BaseModel):
    bilet: BiletHATEOAS

    class Config:
        from_attributes = True


class BiletListResponse(BaseModel):
    links: dict[str, dict[str, str]]
    bilete: list[BiletResponse]

    class Config:
        from_attributes = True




