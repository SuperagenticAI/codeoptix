"""Tests for LLM client utilities."""

from unittest.mock import MagicMock, patch

from codeoptix.utils.llm import (
    AnthropicClient,
    GoogleClient,
    LLMProvider,
    OllamaClient,
    OpenAIClient,
    create_llm_client,
)
from tests.conftest import MockLLMClient


class TestLLMClient:
    """Test LLM client."""

    def test_mock_llm_client_creation(self):
        """Test creating mock LLM client."""
        client = MockLLMClient()
        assert client is not None
        assert hasattr(client, "chat_completion")

    def test_mock_llm_client_chat_completion(self):
        """Test mock LLM client chat completion."""
        client = MockLLMClient(responses={"test": "Test response"})
        response = client.chat_completion(messages=[{"role": "user", "content": "test prompt"}])
        assert response == "Test response"

    def test_mock_llm_client_tracks_calls(self):
        """Test that mock LLM client tracks calls."""
        client = MockLLMClient()
        client.chat_completion(
            messages=[{"role": "user", "content": "test"}], model="gpt-4o", temperature=0.7
        )

        assert len(client.call_history) == 1
        assert client.call_history[0]["model"] == "gpt-4o"
        assert client.call_history[0]["temperature"] == 0.7

    def test_llm_provider_enum(self):
        """Test LLM provider enum."""
        assert LLMProvider.ANTHROPIC == "anthropic"
        assert LLMProvider.OPENAI == "openai"
        assert LLMProvider.GOOGLE == "google"
        assert LLMProvider.OLLAMA == "ollama"

    def test_create_llm_client_providers(self):
        """Test create_llm_client constructs each provider without TypeError and sets model."""
        with patch("codeoptix.utils.llm.anthropic.Anthropic", return_value=MagicMock()):
            client = create_llm_client(LLMProvider.ANTHROPIC, api_key="test-key")
            assert isinstance(client, AnthropicClient)
            assert client.model == "claude-sonnet-5-6"
            assert "claude-opus-5-6" in client.get_available_models()
            assert "claude-sonnet-5-6" in client.get_available_models()

            custom = create_llm_client(
                LLMProvider.ANTHROPIC, api_key="test-key", model="claude-opus-5-6"
            )
            assert custom.model == "claude-opus-5-6"

        with patch("codeoptix.utils.llm.openai.OpenAI", return_value=MagicMock()):
            client = create_llm_client(LLMProvider.OPENAI, api_key="test-key")
            assert isinstance(client, OpenAIClient)
            assert client.model == "gpt-5.2"

        with patch("codeoptix.utils.llm.genai.Client", return_value=MagicMock()):
            client = create_llm_client(LLMProvider.GOOGLE, api_key="test-key")
            assert isinstance(client, GoogleClient)
            assert client.model == "gemini-2.5-flash"

        with patch.object(OllamaClient, "_verify_connection", return_value=None):
            client = create_llm_client(LLMProvider.OLLAMA)
            assert isinstance(client, OllamaClient)
            assert client.model == "llama3.1"
