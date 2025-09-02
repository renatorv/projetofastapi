from fastapi import APIRouter

order_router = APIRouter(prefix="/orders", tags=["Pedidos"])

@order_router.get("/")
async def pedidos():
    """
    Essa é a rota padrão de pedidos do nosso sistema.\n
    Todas as rotas dos pedidos precisam de autenticação.
    """
    return {"mensagem": "Você acessou a rota de pedidos!"}
