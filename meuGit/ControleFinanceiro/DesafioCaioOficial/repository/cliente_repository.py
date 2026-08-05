import boto3

dynamodb = boto3.resource(
    "dynamodb",
    endpoint_url="http://localhost:4566",
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

table = dynamodb.Table("Clientes")


def salvar(cliente):

    table.put_item(
        Item=cliente
    )

def buscar_por_id(cliente_id):

    response = table.get_item(
        Key={
            "id": cliente_id
        }
    )

    return response.get("Item")

def buscar_todos():

    response = table.scan()

    return response.get("Items", [])