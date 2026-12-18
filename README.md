# API REST Serverless de Tarefas (AWS)

API serverless para gerenciamento de tarefas (CRUD: criar, listar e remover) construída na AWS sem servidores dedicados, com foco em baixo custo (Free Tier / On-demand) e segurança seguindo o princípio de **menor privilégio**.

## Arquitetura

`Cliente (curl / navegador)` → `Amazon API Gateway (HTTP API)` → `AWS Lambda (Python 3.12)` → `Amazon DynamoDB`

- **Amazon API Gateway:** Roteamento HTTP (`GET`, `POST`, `DELETE`) com implantação automática no estágio `$default`.
- **AWS Lambda:** Lógica de negócio em Python 3.12 utilizando `boto3`.
- **Amazon DynamoDB:** Banco de dados NoSQL em modo *On-demand* (`Tabela: Tarefas`, Partition Key: `id`).
- **AWS IAM:** Política inline (`acesso-dynamodb-tarefas`) concedendo apenas as ações `PutItem`, `Scan` e `DeleteItem` exclusivamente na tabela `Tarefas`.
- **AWS Budgets:** Alerta configurado (`Zero spend budget`) para monitoramento de custos.

## Endpoints

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/tarefas` | Lista todas as tarefas cadastradas |
| `POST` | `/tarefas` | Cria uma nova tarefa (gera `id` UUID automaticamente) |
| `DELETE` | `/tarefas/{id}` | Remove uma tarefa pelo `id` |

## Como testar (exemplos com `curl`)

Substitua `<INVOKE_URL>` pela URL do seu estágio no API Gateway:

**Listar tarefas**
```bash
curl https://<INVOKE_URL>/tarefas

criar tarefa 

curl -X POST https://<INVOKE_URL>/tarefas \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Estudar AWS"}'

remover tarefa

  curl -X DELETE https://<INVOKE_URL>/tarefas/<ID_DA_TAREFA>
