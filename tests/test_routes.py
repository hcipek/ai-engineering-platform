from unittest.mock import AsyncMock

import pytest

from app.schemas.chat import ChatResponse
from app.services.llm.base import LLMError


def test_successful_chat_request(client, mock_provider):
    mock_provider.generate = AsyncMock(
        return_value=ChatResponse(answer="Hello!", model="gpt-4")
    )

    response = client.post("/api/v1/chat", json={"message": "Hello!"})

    assert response.status_code == 200
    assert response.json() == {"answer": "Hello!", "model": "gpt-4"}
    mock_provider.generate.assert_awaited_once_with("Hello!")


def test_failed_502_status_returning_chat_request(client, mock_provider):
    mock_provider.generate = AsyncMock(
        side_effect=LLMError("secret detail"),
    )

    response = client.post("/api/v1/chat", json={"message": "Hello!"})

    assert response.status_code == 502
    assert response.json() == {"detail": "AI provider request failed."}
    mock_provider.generate.assert_awaited_once_with("Hello!")


@pytest.mark.parametrize(
    "message", ["", "a" * 4001], ids=["empty_message", "too_long_message"]
)
def test_failed_request_with_invalid_message(client, mock_provider, message):
    mock_provider.generate = AsyncMock()

    response = client.post("/api/v1/chat", json={"message": message})

    assert response.status_code == 422
    mock_provider.generate.assert_not_called()
