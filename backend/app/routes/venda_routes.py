from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.venda_schema import VendaCreate, VendaResponse, VendaStatusUpdate
from app.services.venda_service import (
    criar_venda, listar_vendas, buscar_venda,
    listar_vendas_por_cliente, atualizar_status
)

router = APIRouter(prefix="/vendas", tags=["Vendas"])

@router.post("/", response_model=VendaResponse)
def registrar_venda(venda: VendaCreate, db: Session = Depends(get_db)):
    resultado = criar_venda(db, venda)
    if resultado is None:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    if resultado == "estoque_insuficiente":
        raise HTTPException(status_code=400, detail="Estoque insuficiente")
    return resultado

@router.get("/", response_model=list[VendaResponse])
def listar(db: Session = Depends(get_db)):
    return listar_vendas(db)

@router.get("/cliente/{cliente_id}", response_model=list[VendaResponse])
def vendas_por_cliente(cliente_id: int, db: Session = Depends(get_db)):
    return listar_vendas_por_cliente(db, cliente_id)

@router.get("/{venda_id}", response_model=VendaResponse)
def buscar(venda_id: int, db: Session = Depends(get_db)):
    venda = buscar_venda(db, venda_id)
    if not venda:
        raise HTTPException(status_code=404, detail="Venda não encontrada")
    return venda

@router.patch("/{venda_id}/status", response_model=VendaResponse)
def atualizar_status_venda(venda_id: int, dados: VendaStatusUpdate, db: Session = Depends(get_db)):
    venda = atualizar_status(db, venda_id, dados)
    if not venda:
        raise HTTPException(status_code=404, detail="Venda não encontrada")
    return venda