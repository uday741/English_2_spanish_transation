import pytest
from unittest.mock import MagicMock
from app.infrastructure.llm.openai_embedding import OpenAIEmbeddingService

def test_get_embedding():
    mock_client = MagicMock()
    mock_response = MagicMock()
    mock_response.data = [MagicMock(embedding=[0.1, 0.2, 0.3])]
    mock_client.embeddings.create.return_value = mock_response
    
    service = OpenAIEmbeddingService()
    service.client = mock_client
    
    embedding = service.get_embedding("hello")
    assert embedding == [0.1, 0.2, 0.3]
    mock_client.embeddings.create.assert_called_once()
