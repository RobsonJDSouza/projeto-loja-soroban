from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.produto import Produto, MovimentacaoEstoque, TipoMovimentacao
from app.schemas.produto_schema import ProdutoCreate, MovimentacaoCreate

# --- CRUD Produto ---
def criar_produto(db: Session, produto: ProdutoCreate):
    novo = Produto(**produto.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

def listar_produtos(db: Session):
    return db.query(Produto).all()

def buscar_produto(db: Session, produto_id: int):
    return db.query(Produto).filter(Produto.id == produto_id).first()

def atualizar_produto(db: Session, produto_id: int, dados: ProdutoCreate):
    produto = buscar_produto(db, produto_id)
    if not produto:
        return None
    for campo, valor in dados.model_dump().items():
        setattr(produto, campo, valor)
    db.commit()
    db.refresh(produto)
    return produto

def deletar_produto(db: Session, produto_id: int):
    produto = buscar_produto(db, produto_id)
    if not produto:
        return None
    db.delete(produto)
    db.commit()
    return produto

# --- Movimentação de Estoque ---
def registrar_movimentacao(db: Session, dados: MovimentacaoCreate):
    produto = buscar_produto(db, dados.produto_id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    if dados.tipo == TipoMovimentacao.saida:
        if produto.estoque < dados.quantidade:
            raise HTTPException(
                status_code=400,
                detail=f"Estoque insuficiente. Disponível: {produto.estoque}"
            )
        produto.estoque -= dados.quantidade
    else:
        produto.estoque += dados.quantidade

    movimentacao = MovimentacaoEstoque(**dados.model_dump())
    db.add(movimentacao)
    db.commit()
    db.refresh(movimentacao)
    return movimentacao

def listar_movimentacoes(db: Session, produto_id: int):
    return (
        db.query(MovimentacaoEstoque)
        .filter(MovimentacaoEstoque.produto_id == produto_id)
        .order_by(MovimentacaoEstoque.data.desc())
        .all()
    )

def produtos_estoque_baixo(db: Session):
    return (
        db.query(Produto)
        .filter(Produto.estoque <= Produto.estoque_minimo)
        .all()
    )