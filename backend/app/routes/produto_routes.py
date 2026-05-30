from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.produto_schema import (
    ProdutoCreate, ProdutoResponse, ProdutoEstoqueBaixo,
    MovimentacaoCreate, MovimentacaoResponse
)
from app.services.produto_service import (
    criar_produto, listar_produtos, buscar_produto,
    atualizar_produto, deletar_produto,
    registrar_movimentacao, listar_movimentacoes, produtos_estoque_baixo
)

router = APIRouter(prefix="/produtos", tags=["Produtos"])

# --- CRUD ---
@router.post("/", response_model=ProdutoResponse)
def criar(produto: ProdutoCreate, db: Session = Depends(get_db)):
    return criar_produto(db, produto)

@router.get("/", response_model=list[ProdutoResponse])
def listar(db: Session = Depends(get_db)):
    return listar_produtos(db)

@router.get("/estoque-baixo", response_model=list[ProdutoEstoqueBaixo])
def alerta_estoque_baixo(db: Session = Depends(get_db)):
    return produtos_estoque_baixo(db)

@router.get("/{produto_id}", response_model=ProdutoResponse)
def buscar(produto_id: int, db: Session = Depends(get_db)):
    produto = buscar_produto(db, produto_id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

@router.put("/{produto_id}", response_model=ProdutoResponse)
def atualizar(produto_id: int, dados: ProdutoCreate, db: Session = Depends(get_db)):
    produto = atualizar_produto(db, produto_id, dados)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

@router.delete("/{produto_id}")
def deletar(produto_id: int, db: Session = Depends(get_db)):
    if not deletar_produto(db, produto_id):
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return {"mensagem": "Produto deletado com sucesso"}

# --- Movimentações ---
@router.post("/movimentacoes/", response_model=MovimentacaoResponse)
def movimentar(dados: MovimentacaoCreate, db: Session = Depends(get_db)):
    return registrar_movimentacao(db, dados)

@router.get("/{produto_id}/movimentacoes/", response_model=list[MovimentacaoResponse])
def historico(produto_id: int, db: Session = Depends(get_db)):
    return listar_movimentacoes(db, produto_id)