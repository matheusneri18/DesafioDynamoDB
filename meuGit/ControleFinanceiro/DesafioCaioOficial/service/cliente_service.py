import uuid

from fastapi import HTTPException

from validators.cliente_validator import (
    validar_cpf,
    validar_maioridade
)

from repository.cliente_repository import (
    salvar
)

from repository.cliente_repository import (
    buscar_por_id
)

from repository.cliente_repository import (
    salvar,
    buscar_por_id,
    buscar_todos
)


def cadastrar(cliente):

    if not validar_cpf(cliente.cpf):

        raise HTTPException(
            status_code=400,
            detail="CPF inválido."
        )

    if not validar_maioridade(
        cliente.data_nascimento
    ):

        raise HTTPException(
            status_code=400,
            detail="Cliente deve possuir 18 anos ou mais."
        )

    cliente_id = str(uuid.uuid4())

    registro = {
        "id": cliente_id,
        "nome": cliente.nome,
        "cpf": cliente.cpf,
        "data_nascimento": cliente.data_nascimento
    }

    salvar(registro)

    return {
        "mensagem": "Cliente cadastrado com sucesso.",
        "id": cliente_id
    }

def buscar(cliente_id):

    cliente = buscar_por_id(cliente_id)

    if not cliente:

        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado."
        )

    return cliente

def listar_todos():

    return buscar_todos()