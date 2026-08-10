from unittest.mock import patch, Mock

from service.cliente_service import buscar, cadastrar, listar_todos

import pytest

from fastapi import HTTPException


#TESTE CADASTRO COM SUCESSO

@patch("service.cliente_service.salvar")
@patch("service.cliente_service.validar_maioridade")
@patch("service.cliente_service.validar_cpf")
def test_cadastrar_cliente_sucesso(
    mock_validar_cpf,
    mock_validar_maioridade,
    mock_salvar
):

    mock_validar_cpf.return_value = True
    mock_validar_maioridade.return_value = True

    cliente = Mock()
    cliente.nome = "Matheus"
    cliente.cpf = "12345678901"
    cliente.data_nascimento = "2000-01-01"

    resultado = cadastrar(cliente)

    assert resultado["mensagem"] == "Cliente cadastrado com sucesso."

    mock_salvar.assert_called_once()



#TESTE CADASTRO COM CPF INVÁLIDO

@patch("service.cliente_service.validar_cpf")
def test_cadastrar_cliente_cpf_invalido(
    mock_validar_cpf
):

    mock_validar_cpf.return_value = False

    cliente = Mock()
    cliente.cpf = "000"

    with pytest.raises(HTTPException) as erro:

        cadastrar(cliente)

    assert erro.value.status_code == 400

    assert erro.value.detail == "CPF inválido."


#TESTE CADASTRO COM CLIENTE MENOR DE IDADE

@patch("service.cliente_service.validar_maioridade")
@patch("service.cliente_service.validar_cpf")
def test_cadastrar_cliente_menor_idade(
    mock_validar_cpf,
    mock_validar_maioridade
):

    mock_validar_cpf.return_value = True
    mock_validar_maioridade.return_value = False

    cliente = Mock()
    cliente.cpf = "12345678901"
    cliente.data_nascimento = "2020-01-01"

    with pytest.raises(HTTPException) as erro:

        cadastrar(cliente)

    assert erro.value.status_code == 400

    assert (
        erro.value.detail
        == "Cliente deve possuir 18 anos ou mais."
    )


#TESTE BUSCAR CLIENTE COM SUCESSO

@patch("service.cliente_service.buscar_por_id")
def test_buscar_cliente_sucesso(
    mock_buscar
):

    mock_buscar.return_value = {
        "id": "1",
        "nome": "Matheus"
    }

    resultado = buscar("1")

    assert resultado["id"] == "1"


#TESTE BUSCAR CLIENTE NÃO ENCONTRADO

@patch("service.cliente_service.buscar_por_id")
def test_buscar_cliente_nao_encontrado(
    mock_buscar
):

    mock_buscar.return_value = None

    with pytest.raises(HTTPException) as erro:

        buscar("999")

    assert erro.value.status_code == 404

    assert (
        erro.value.detail
        == "Cliente não encontrado."
    )


#TESTE LISTAR TODOS CLIENTES COM SUCESSO 

@patch("service.cliente_service.buscar_todos")
def test_listar_todos(
    mock_buscar_todos
):

    mock_buscar_todos.return_value = [
        {
            "id": "1",
            "nome": "Matheus"
        },
        {
            "id": "2",
            "nome": "João"
        }
    ]

    resultado = listar_todos()

    assert len(resultado) == 2