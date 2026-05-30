from sqlalchemy.orm import Session
from app.models.cliente import Cliente
from app.schemas.cliente_schema import ClienteCreate

def criar_cliente(db: Session, dados: ClienteCreate):
    cliente = Cliente(**dados.model_dump())
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente

def listar_clientes(db: Session):
    return db.query(Cliente).all()

def buscar_cliente(db: Session, cliente_id: int):
    return db.query(Cliente).filter(Cliente.id == cliente_id).first()

def buscar_por_cpf_cnpj(db: Session, cpf_cnpj: str):
    return db.query(Cliente).filter(Cliente.cpf_cnpj == cpf_cnpj).first()

def buscar_por_email(db: Session, email: str):
    return db.query(Cliente).filter(Cliente.email == email).first()

def atualizar_cliente(db: Session, cliente_id: int, dados: ClienteCreate):
    cliente = buscar_cliente(db, cliente_id)
    if not cliente:
        return None
    for campo, valor in dados.model_dump().items():
        setattr(cliente, campo, valor)
    db.commit()
    db.refresh(cliente)
    return cliente

def deletar_cliente(db: Session, cliente_id: int):
    cliente = buscar_cliente(db, cliente_id)
    if not cliente:
        return None
    db.delete(cliente)
    db.commit()
    return cliente