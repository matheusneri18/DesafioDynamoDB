from fastapi import FastAPI
from fastapi.testclient import TestClient
from unittest.mock import patch

from controller.cliente_controller import router

app = FastAPI()
app.include_router(router)

client = TestClient(app)


#TESTE DE CADASTRO DE CLIENTE

@patch("controller.cliente_controller.cadastrar")
def test_cadastrar_cliente(mock_cadastrar):

    mock_cadastrar.return_value = {
        "mensagem": "Cliente cadastrado"
    }

    payload = {
        "nome": "Matheus",
        "cpf": "64923174080",
        "data_nascimento": "01-01-2000"

    }

    response = client.post(
        "/clientes",
        json=payload
    )

    assert response.status_code == 200
    assert response.json() == {
        "mensagem": "Cliente cadastrado"
    }

#TESTE DE BUSCA DE CLIENTE
@patch("controller.cliente_controller.buscar")
def test_busca_cliente(mock_buscar):

    mock_buscar.return_value = {
        "id": "1",
        "nome": "Matheus"
    }

    response = client.get("/clientes/1")

    assert response.status_code == 200
    assert response.json()["nome"] == "Matheus"


#TESTE DE LISTAGEM DE CLIENTES
@patch("controller.cliente_controller.listar_todos")
def test_listar_clientes(mock_listar):

    mock_listar.return_value = [
        {
            "id": "1",
            "nome": "Matheus"
        },
        {
            "id": "2",
            "nome": "Joao"
        }
    ]

    response = client.get("/clientes")

    assert response.status_code == 200
    assert len(response.json()) == 2