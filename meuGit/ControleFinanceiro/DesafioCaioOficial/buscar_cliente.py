import json
import sys
import boto3
from decimal import Decimal

if len(sys.argv) != 2:
    print("Uso: python buscar_cliente.py <cliente_id>")
    sys.exit(1)

cliente_id = sys.argv[1]

dynamodb = boto3.resource(
    "dynamodb",
    #endpoint_url="http://localhost:4556",
    region_name="us-east-1",
    aws_access_key_id="fake",
    aws_secret_access_key="fake"
)

tabela = dynamodb.Table("Clientes")

response = tabela.get_item(
    Key={
        "cliente_id": cliente_id
    }
)

cliente = response.get("Item")


def decimal_default(obj):
    if isinstance(obj, Decimal):
        return int(obj)
    raise TypeError


if cliente:
    print(
        json.dumps(
            cliente,
            indent=4,
            ensure_ascii=False,
            default=decimal_default
        )
    )
else:
    print(
        json.dumps(
            {"erro": "Cliente não encontrado"},
            indent=4,
            ensure_ascii=False
        )
    )