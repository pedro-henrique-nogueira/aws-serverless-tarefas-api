import json
import uuid
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tarefas')

def lambda_handler(event, context):
    # API Gateway HTTP API (v2)
    method = event.get('requestContext', {}).get('http', {}).get('method', '')
    path_params = event.get('pathParameters') or {}

    try:
        if method == 'GET':
            response = table.scan()
            return _resp(200, response.get('Items', []))

        elif method == 'POST':
            body = json.loads(event.get('body') or '{}')
            titulo = body.get('titulo')
            if not titulo:
                return _resp(400, {'erro': 'Campo "titulo" obrigatorio'})
            item = {
                'id': str(uuid.uuid4()),
                'titulo': titulo,
                'concluida': False
            }
            table.put_item(Item=item)
            return _resp(201, item)

        elif method == 'DELETE':
            item_id = path_params.get('id')
            if not item_id:
                return _resp(400, {'erro': 'ID nao informado na URL'})
            table.delete_item(Key={'id': item_id})
            return _resp(200, {'mensagem': f'Tarefa {item_id} removida'})

        return _resp(405, {'erro': f'Metodo {method} nao suportado'})

    except Exception as e:
        return _resp(500, {'erro': str(e)})

def _resp(status, body):
    return {
        'statusCode': status,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps(body)
    }
