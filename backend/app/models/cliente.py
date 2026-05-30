from sqlalchemy import Column, Integer, String, Date, Enum, Text
from sqlalchemy.orm import relationship
from app.database import Base
import enum

class TipoCliente(str, enum.Enum):
    fisica = "fisica"
    juridica = "juridica"

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    tipo = Column(Enum(TipoCliente), nullable=False, default=TipoCliente.fisica)
    nome = Column(String(100), nullable=False)
    cpf_cnpj = Column(String(18), unique=True, nullable=True)
    email = Column(String(100), nullable=True)
    telefone = Column(String(30), nullable=True)
    data_nascimento = Column(Date, nullable=True)

    # Endereço
    rua = Column(String(200), nullable=True)
    numero = Column(String(10), nullable=True)
    complemento = Column(String(100), nullable=True)
    bairro = Column(String(100), nullable=True)
    cidade = Column(String(100), nullable=True)
    estado = Column(String(100), nullable=True)
    cep = Column(String(9), nullable=True)

    observacoes = Column(Text, nullable=True)

    vendas = relationship("Venda", back_populates="cliente")