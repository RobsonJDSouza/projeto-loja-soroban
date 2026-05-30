from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date
from app.models.cliente import TipoCliente

class ClienteCreate(BaseModel):
    tipo: TipoCliente = TipoCliente.fisica
    nome: str
    cpf_cnpj: Optional[str] = None
    email: Optional[str] = None
    telefone: Optional[str] = None
    data_nascimento: Optional[date] = None

    # Endereço
    rua: Optional[str] = None
    numero: Optional[str] = None
    complemento: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None

    observacoes: Optional[str] = None

class ClienteResponse(ClienteCreate):
    id: int

    class Config:
        from_attributes = True

class ClienteResumido(BaseModel):
    id: int
    nome: str
    cpf_cnpj: Optional[str] = None
    telefone: Optional[str] = None

    class Config:
        from_attributes = True