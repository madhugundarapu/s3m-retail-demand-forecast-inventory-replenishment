import boto3
import csv
import io
from decimal import Decimal
from datetime import datetime

# AWS Clients
s3 = boto3.client('s3')
dynamodb = boto3.resource('dynamodb')

# DynamoDB Tables
AGG_TABLE = dynamodb.Table('s3m_daily_product_demand')

def lambda_handler(event, context):
    print("Lambda execution started")

    # Get S3 details
    bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    print(f"Processing file: s3://{bucket}/{key}")

    # Read CSV file
    obj = s3.get_object(Bucket=bucket, Key=key)
    csv_data = obj['Body'].read().decode('utf-8')

    reader = csv.DictReader(io.StringIO(csv_data))

    for row in reader:
        try:
            product_id = row['product_name']          # Mapping CSV → DynamoDB
            sale_date = row['transaction_date']       # CSV column
            quantity = int(row['quantity'])

            print(f"Updating product={product_id}, date={sale_date}, qty={quantity}")

            # Update aggregated demand table
            AGG_TABLE.update_item(
                Key={
                    'product_id': str(product_id),
                    'date': str(sale_date)
                },
                UpdateExpression="ADD total_quantity :qty",
                ExpressionAttributeValues={
                    ':qty': quantity
                }
            )

        except Exception as e:
            print("Error processing row:", row)
            print(str(e))

    return {
        "statusCode": 200,
        "body": "CSV processed and daily product demand aggregated successfully"
    }