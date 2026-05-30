# ==========================================
# FASTAPI
# ==========================================
from fastapi import FastAPI

# ==========================================
# BANCO DE DADOS
# ==========================================
from app.database import Base
from app.database import engine

# ==========================================
# MODELS (TABELAS SQL)
# ==========================================
from app.models.produto import Produto, Categoria, MovimentacaoEstoque
from app.models.cliente import Cliente
from app.models.venda import Venda

# ==========================================
# ROTAS
# ==========================================
from app.routes.produto_routes import router as produto_router
from app.routes.cliente_routes import router as cliente_router
from app.routes.venda_routes import router as venda_router
from app.routes.categoria_routes import router as categoria_router

Base.metadata.create_all(bind=engine)

# ==========================================
# INICIALIZAÇÃO DA API
# ==========================================
app = FastAPI(
    title="Sistema Loja",
    version="1.0.0"
)

# ==========================================
# REGISTRO DAS ROTAS
# ==========================================
app.include_router(produto_router)
app.include_router(cliente_router)
app.include_router(venda_router)
app.include_router(categoria_router)

# ==========================================
# ROTA PRINCIPAL
# ==========================================
@app.get("/")
def home():
    return {"mensagem": "API funcionando"}