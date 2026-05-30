from sqlalchemy import Column, Integer, Float, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base
import enum

class StatusVenda(str, enum.Enum):
    pendente = "pendente"
    pago = "pago"
    cancelado = "cancelado"

class Venda(Base):
    __tablename__ = "vendas"

    id = Column(Integer, primary_key=True, index=True)
    cliente_id = Column(Integer, ForeignKey("clientes.id"))
    produto_id = Column(Integer, ForeignKey("produtos.id"))
    quantidade = Column(Integer, nullable=False)
    valor_total = Column(Float, nullable=False)
    status = Column(Enum(StatusVenda), default=StatusVenda.pendente, nullable=False)
    data_venda = Column(DateTime, default=datetime.utcnow)

    cliente = relationship("Cliente", back_populates="vendas")
    produto = relationship("Produto", back_populates="vendas")