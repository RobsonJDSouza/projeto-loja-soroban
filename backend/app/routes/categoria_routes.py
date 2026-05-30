from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.categoria_schema import CategoriaCreate, CategoriaResponse
from app.services.categoria_service import (
    criar_categoria, listar_categorias, buscar_categoria, deletar_categoria
)

router = APIRouter(prefix="/categorias", tags=["Categorias"])

@router.post("/", response_model=CategoriaResponse)
def criar(dados: CategoriaCreate, db: Session = Depends(get_db)):
    return criar_categoria(db, dados)

@router.get("/", response_model=list[CategoriaResponse])
def listar(db: Session = Depends(get_db)):
    return listar_categorias(db)

@router.get("/{categoria_id}", response_model=CategoriaResponse)
def buscar(categoria_id: int, db: Session = Depends(get_db)):
    categoria = buscar_categoria(db, categoria_id)
    if not categoria:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    return categoria

@router.delete("/{categoria_id}")
def deletar(categoria_id: int, db: Session = Depends(get_db)):
    if not deletar_categoria(db, categoria_id):
        raise HTTPException(status_code=404, detail="Categoria não encontrada")
    return {"mensagem": "Categoria deletada com sucesso"}