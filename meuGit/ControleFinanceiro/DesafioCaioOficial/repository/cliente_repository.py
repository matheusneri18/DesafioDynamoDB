import json
import boto3

lambda_client = boto3.client(
    "lambda",
    region_name="sa-east-1"
)


def salvar(cliente):

    payload = {
        "acao": "salvar",
        "cliente": cliente
    }

    lambda_client.invoke(
        FunctionName="DesafioCaioLambda",
        InvocationType="RequestResponse",
        Payload=json.dumps(payload)
    )


def buscar_por_id(cliente_id):

    payload = {
        "acao": "buscar_por_id",
        "id": cliente_id
    }

    response = lambda_client.invoke(
        FunctionName="DesafioCaioLambda",
        InvocationType="RequestResponse",
        Payload=json.dumps(payload)
    )

    retorno = json.loads(
        response["Payload"].read()
    )

    return retorno


def buscar_todos():

    payload = {
        "acao": "buscar_todos"
    }

    response = lambda_client.invoke(
        FunctionName="DesafioCaioLambda",
        InvocationType="RequestResponse",
        Payload=json.dumps(payload)
    )

    retorno = json.loads(
        response["Payload"].read()
    )

    return retorno 