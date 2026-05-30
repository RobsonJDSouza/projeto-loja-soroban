from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from app.models.venda import StatusVenda

class ClienteMini(BaseModel):
    id: int
    nome: str
    class Config:
        from_attributes = True

class ProdutoMini(BaseModel):
    id: int
    nome: str
    class Config:
        from_attributes = True

class VendaCreate(BaseModel):
    cliente_id: int
    produto_id: int
    quantidade: int
    status: StatusVenda = StatusVenda.pendente

class VendaStatusUpdate(BaseModel):
    status: StatusVenda

class VendaResponse(BaseModel):
    id: int
    quantidade: int
    valor_total: float
    status: StatusVenda
    data_venda: datetime
    cliente: ClienteMini
    produto: ProdutoMini

    class Config:
        from_attributes = True