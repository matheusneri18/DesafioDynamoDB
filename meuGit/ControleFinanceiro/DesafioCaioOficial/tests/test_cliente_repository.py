from unittest.mock import patch

from repository.cliente_repository import (
    salvar,
    buscar_por_id,
    buscar_todos
)

#TESTE DE SALVAR
@patch("repository.cliente_repository.table")
def test_salvar_cliente(mock_table):

    cliente = {
        "id": "1",
        "nome": "Matheus",
        "cpf": "12345678901"
    }

    salvar(cliente)

    mock_table.put_item.assert_called_once_with(
        Item=cliente
    )


#TESTE DE BUSCAR POR ID COM SUCESSO
@patch("repository.cliente_repository.table")
def test_salvar_cliente(mock_table):

    cliente = {
        "id": "1",
        "nome": "Matheus",
        "cpf": "12345678901"
    }

    salvar(cliente)

    mock_table.put_item.assert_called_once_with(
        Item=cliente
    )


#TESTE BUSCAR POR ID SEM RETORNO
@patch("repository.cliente_repository.table")
def test_busca_cliente_por_id_nao_encontrado(
    mock_table
):

    mock_table.get_item.return_value = {}

    resultado = buscar_por_id("999")

    assert resultado is None

    mock_table.get_item.assert_called_once_with(
        Key={
            "id": "999"
        }
    )


#TESTE BUSCAR TODOS COM REGISTRO
@patch("repository.cliente_repository.table")
def test_listar_todos(mock_table):

    mock_table.scan.return_value = {
        "Items": [
            {
                "id": "1",
                "nome": "Matheus"
            },
            {
                "id": "2",
                "nome": "Joao"
            }
        ]
    }

    resultado = buscar_todos()

    assert len(resultado) == 2

    mock_table.scan.assert_called_once()


#TESTE LISTAR TODOS VAZIO
@patch("repository.cliente_repository.table")
def test_listar_todos_vazio(mock_table):

    mock_table.scan.return_value = {}

    resultado = buscar_todos()

    assert resultado == []

    mock_table.scan.assert_called_once()
    