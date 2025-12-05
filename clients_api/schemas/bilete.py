from pydantic import BaseModel
from typing import Optional

class BiletBase(BaseModel):
    PachetID: Optional[int] = None
    EvenimentID: Optional[int] = None

class BiletCreate(BiletBase):
    pass