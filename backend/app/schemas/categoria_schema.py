from pydantic import BaseModel
from typing import Optional

class CategoriaCreate(BaseModel):
    nome: str
    parent_id: Optional[int] = None

class CategoriaResponse(CategoriaCreate):
    id: int

    class Config:
        from_attributes = True