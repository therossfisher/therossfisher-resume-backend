import boto3
import json

def lambda_handler(event, context):
    dynamodb = boto3.resource('dynamodb')
    table = dynamodb.Table('visitor-counter')
    
    response = table.update_item(
        Key={'id': 'visitors'},
        UpdateExpression='ADD visits :1',
        ExpressionAttributeValues={':1': 1},
        ReturnValues='UPDATED_NEW'
    )
    
    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Content-Type': 'application/json'
        },
        'body': json.dumps({'visits': int(response['Attributes']['visits'])})
    }
