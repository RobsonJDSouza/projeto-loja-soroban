from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from app.models.produto import TipoMovimentacao

# --- Categoria ---
class CategoriaCreate(BaseModel):
    nome: str
    parent_id: Optional[int] = None

class CategoriaResponse(CategoriaCreate):
    id: int
    class Config:
        from_attributes = True

# --- Produto ---
class ProdutoCreate(BaseModel):
    codigo: Optional[str] = None
    nome: str
    descricao: Optional[str] = None
    preco_custo: float = 0.0
    preco: float
    estoque: int = 0
    estoque_minimo: int = 0
    categoria_id: Optional[int] = None

class ProdutoResponse(ProdutoCreate):
    id: int
    categoria: Optional[CategoriaResponse] = None

    class Config:
        from_attributes = True

class ProdutoEstoqueBaixo(BaseModel):
    id: int
    nome: str
    estoque: int
    estoque_minimo: int

    class Config:
        from_attributes = True

# --- Movimentação ---
class MovimentacaoCreate(BaseModel):
    produto_id: int
    tipo: TipoMovimentacao
    quantidade: int = Field(gt=0, description="Deve ser maior que zero")
    motivo: Optional[str] = None

class MovimentacaoResponse(MovimentacaoCreate):
    id: int
    data: datetime

    class Config:
        from_attributes = True