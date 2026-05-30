from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.cliente_schema import ClienteCreate, ClienteResponse, ClienteResumido
from app.services.cliente_service import (
    criar_cliente, listar_clientes, buscar_cliente,
    buscar_por_cpf_cnpj, buscar_por_email, atualizar_cliente, deletar_cliente
)

router = APIRouter(prefix="/clientes", tags=["Clientes"])

@router.post("/", response_model=ClienteResponse)
def criar(dados: ClienteCreate, db: Session = Depends(get_db)):
    return criar_cliente(db, dados)

@router.get("/", response_model=list[ClienteResponse])
def listar(db: Session = Depends(get_db)):
    return listar_clientes(db)

@router.get("/buscar-cpf-cnpj/{cpf_cnpj}", response_model=ClienteResponse)
def buscar_cpf(cpf_cnpj: str, db: Session = Depends(get_db)):
    cliente = buscar_por_cpf_cnpj(db, cpf_cnpj)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

@router.get("/buscar-email/{email}", response_model=ClienteResponse)
def buscar_email(email: str, db: Session = Depends(get_db)):
    cliente = buscar_por_email(db, email)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

@router.get("/{cliente_id}", response_model=ClienteResponse)
def buscar(cliente_id: int, db: Session = Depends(get_db)):
    cliente = buscar_cliente(db, cliente_id)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente

@router.put("/{cliente_id}", response_model=ClienteResponse)
def atualizar(cliente_id: int, dados: ClienteCreate, db: Session = Depends(get_db)):
    cliente = atualizar_cliente(db, cliente_id, dados)
    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return cliente
    
@router.delete("/{cliente_id}")
def deletar(cliente_id: int, db: Session = Depends(get_db)):
    if not deletar_cliente(db, cliente_id):
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return {"mensagem": "Cliente deletado com sucesso"}