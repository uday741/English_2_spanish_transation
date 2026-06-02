import pytest
from unittest.mock import MagicMock
from openai import RateLimitError
from app.infrastructure.llm.openai_provider import OpenAIProvider

def test_openai_translate_retry():
    mock_client = MagicMock()
    # Simulate rate limit then success
    mock_client.chat.completions.create.side_effect = [
        RateLimitError(message="limit", response=MagicMock(), body=None),
        MagicMock(choices=[MagicMock(message=MagicMock(content="translated"))])
    ]
    
    provider = OpenAIProvider()
    provider.client = mock_client
    
    result = provider.translate("hello", "es")
    
    assert result == "translated"
    assert mock_client.chat.completions.create.call_count == 2

def test_openai_cost_estimation():
    provider = OpenAIProvider()
    text = "hello" * 1000 # 5000 chars -> ~1250 tokens
    cost = provider.estimate_cost(text)
    assert cost > 0
