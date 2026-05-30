from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base
import enum

class TipoMovimentacao(str, enum.Enum):
    entrada = "entrada"
    saida = "saida"

class Categoria(Base):
    __tablename__ = "categorias"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    parent_id = Column(Integer, ForeignKey("categorias.id"), nullable=True)

    subcategorias = relationship("Categoria", backref="parent", remote_side=[id])
    produtos = relationship("Produto", back_populates="categoria")

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    codigo = Column(String(50), unique=True, nullable=True)       # SKU / código interno
    nome = Column(String(100), nullable=False)
    descricao = Column(String(500), nullable=True)
    preco_custo = Column(Float, default=0.0)
    preco = Column(Float, nullable=False)                          # preço de venda
    estoque = Column(Integer, default=0)
    estoque_minimo = Column(Integer, default=0)                    # alerta de estoque baixo
    categoria_id = Column(Integer, ForeignKey("categorias.id"), nullable=True)

    categoria = relationship("Categoria", back_populates="produtos")
    vendas = relationship("Venda", back_populates="produto")
    movimentacoes = relationship("MovimentacaoEstoque", back_populates="produto")

class MovimentacaoEstoque(Base):
    __tablename__ = "movimentacoes_estoque"

    id = Column(Integer, primary_key=True, index=True)
    produto_id = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    tipo = Column(Enum(TipoMovimentacao), nullable=False)          # entrada ou saida
    quantidade = Column(Integer, nullable=False)
    motivo = Column(String(255), nullable=True)                    # ex: "Compra", "Venda", "Ajuste"
    data = Column(DateTime(timezone=True), server_default=func.now())

    produto = relationship("Produto", back_populates="movimentacoes")