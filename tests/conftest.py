import os

os.environ["LLM_PROVIDERS__OPENAI__API_KEY"] = "test-key"
os.environ["LLM_PROVIDERS__OPENAI__MODEL"] = "test-model"
os.environ["LLM_PROVIDERS__CLAUDE__API_KEY"] = "test-key"
os.environ["LLM_PROVIDERS__CLAUDE__MODEL"] = "test-model"

from unittest.mock import MagicMock

import pytest
from fastapi.testclient import TestClient

from app.dependencies.llm import get_llm_provider
from app.main import app


@pytest.fixture
def mock_provider():
    return MagicMock()


@pytest.fixture
def client(mock_provider):
    app.dependency_overrides[get_llm_provider] = lambda: mock_provider
    yield TestClient(app)
    app.dependency_overrides.clear()
