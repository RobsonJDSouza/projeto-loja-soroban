from sqlalchemy.orm import Session
from app.models.venda import Venda, StatusVenda
from app.models.produto import Produto
from app.schemas.venda_schema import VendaCreate, VendaStatusUpdate

def criar_venda(db: Session, venda: VendaCreate):
    produto = db.query(Produto).filter(Produto.id == venda.produto_id).first()

    if not produto:
        return None

    if produto.estoque < venda.quantidade:
        return "estoque_insuficiente"

    valor_total = produto.preco * venda.quantidade
    produto.estoque -= venda.quantidade

    nova_venda = Venda(
        cliente_id=venda.cliente_id,
        produto_id=venda.produto_id,
        quantidade=venda.quantidade,
        valor_total=valor_total,
        status=venda.status
    )

    db.add(nova_venda)
    db.commit()
    db.refresh(nova_venda)
    return nova_venda

def listar_vendas(db: Session):
    return db.query(Venda).all()

def buscar_venda(db: Session, venda_id: int):
    return db.query(Venda).filter(Venda.id == venda_id).first()

def listar_vendas_por_cliente(db: Session, cliente_id: int):
    return db.query(Venda).filter(Venda.cliente_id == cliente_id).all()

def atualizar_status(db: Session, venda_id: int, dados: VendaStatusUpdate):
    venda = buscar_venda(db, venda_id)
    if not venda:
        return None
    venda.status = dados.status
    db.commit()
    db.refresh(venda)
    return venda