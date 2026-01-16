from pydantic import BaseModel, Field
from typing import Annotated

class AuthRequest(BaseModel):
    email: Annotated[str, Field(max_length=100)]
    password: Annotated[str, Field(max_length=100)]

