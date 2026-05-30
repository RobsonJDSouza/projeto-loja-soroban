from sqlalchemy.orm import Session
from app.models.produto import Categoria
from app.schemas.categoria_schema import CategoriaCreate

def criar_categoria(db: Session, dados: CategoriaCreate):
    categoria = Categoria(**dados.model_dump())
    db.add(categoria)
    db.commit()
    db.refresh(categoria)
    return categoria

def listar_categorias(db: Session):
    return db.query(Categoria).all()

def buscar_categoria(db: Session, categoria_id: int):
    return db.query(Categoria).filter(Categoria.id == categoria_id).first()

def deletar_categoria(db: Session, categoria_id: int):
    categoria = buscar_categoria(db, categoria_id)
    if not categoria:
        return None
    db.delete(categoria)
    db.commit()
    return categoria