# therossfisher.xyz — Resume Backend

Serverless visitor counter API using AWS Lambda, API Gateway, and DynamoDB.

## Stack
- **Function:** AWS Lambda (Python 3.12)
- **API:** AWS API Gateway HTTP API
- **Database:** AWS DynamoDB
- **Infrastructure:** Terraform
- **CI/CD:** GitHub Actions

## API Endpoint
GET /visits — returns current visitor count and increments by 1

## Testing
```bash
pytest lambda/test_lambda.py -v
```
