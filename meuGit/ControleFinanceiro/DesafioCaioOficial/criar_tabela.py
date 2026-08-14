import boto3

dynamodb = boto3.resource(
    "dynamodb",
    #endpoint_url="http://localhost:4566",
    region_name="us-east-1",
    aws_access_key_id="test",
    aws_secret_access_key="test"
)

try:

    tabela = dynamodb.create_table(
        TableName="Clientes",
        KeySchema=[
            {
                "AttributeName": "id",
                "KeyType": "HASH"
            }
        ],
        AttributeDefinitions=[
            {
                "AttributeName": "id",
                "AttributeType": "S"
            }
        ],
        BillingMode="PAY_PER_REQUEST"
    )

    tabela.wait_until_exists()

    print("Tabela criada com sucesso.")

except Exception as e:
    print(e)