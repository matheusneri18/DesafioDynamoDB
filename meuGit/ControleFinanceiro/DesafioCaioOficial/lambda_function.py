import boto3

dynamodb = boto3.resource(
    "dynamodb",
    region_name="us-east-1"
)

table = dynamodb.Table("Clientes")


def lambda_handler(event, context):

    acao = event.get("acao")

    if acao == "salvar":

        table.put_item(
            Item=event["cliente"]
        )

        return {
            "success": True
        }

    if acao == "buscar_por_id":

        response = table.get_item(
            Key={
                "id": event["id"]
            }
        )

        return response.get("Item")

    if acao == "buscar_todos":

        response = table.scan()

        return response.get(
            "Items",
            []
        )

    return {
        "erro": "acao nao suportada"
    }