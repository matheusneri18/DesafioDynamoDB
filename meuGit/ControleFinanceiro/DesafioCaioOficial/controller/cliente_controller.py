from fastapi import APIRouter

from models.cliente import Cliente

from service.cliente_service import (
    cadastrar
)

from service.cliente_service import (
    cadastrar,
    buscar
)

from service.cliente_service import (
    cadastrar,
    buscar,
    listar_todos
)


router = APIRouter()


@router.post("/clientes")
def cadastrar_cliente(cliente: Cliente):

    return cadastrar(cliente)



@router.get("/clientes/{cliente_id}")
def buscar_cliente(cliente_id: str):

    return buscar(cliente_id)



@router.get("/clientes")
def listar_clientes():

    return listar_todos()