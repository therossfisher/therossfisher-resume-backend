import json
import pytest
from unittest.mock import patch, MagicMock
from lambda_function import lambda_handler

def test_lambda_returns_200():
    with patch('boto3.resource') as mock_boto:
        mock_table = MagicMock()
        mock_boto.return_value.Table.return_value = mock_table
        mock_table.update_item.return_value = {
            'Attributes': {'visits': 5}
        }
        result = lambda_handler({}, {})
        assert result['statusCode'] == 200

def test_lambda_returns_visits():
    with patch('boto3.resource') as mock_boto:
        mock_table = MagicMock()
        mock_boto.return_value.Table.return_value = mock_table
        mock_table.update_item.return_value = {
            'Attributes': {'visits': 5}
        }
        result = lambda_handler({}, {})
        body = json.loads(result['body'])
        assert 'visits' in body
        assert body['visits'] == 5

def test_lambda_returns_cors_header():
    with patch('boto3.resource') as mock_boto:
        mock_table = MagicMock()
        mock_boto.return_value.Table.return_value = mock_table
        mock_table.update_item.return_value = {
            'Attributes': {'visits': 1}
        }
        result = lambda_handler({}, {})
        assert result['headers']['Access-Control-Allow-Origin'] == '*'
