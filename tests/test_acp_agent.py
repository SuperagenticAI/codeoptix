"""Tests for the CodeOptiX ACP agent."""

import asyncio

import pytest
from acp.exceptions import RequestError
from acp.schema import PromptResponse

from codeoptix.acp.agent import CodeOptiXAgent


def test_prompt_without_client_raises_request_error():
    agent = CodeOptiXAgent()
    with pytest.raises(RequestError) as exc_info:
        asyncio.run(agent.prompt(prompt=[], session_id="s1"))
    assert exc_info.value.code == -32603


def test_prompt_response_stop_reasons_are_valid():
    # Guard against stop reasons that the ACP schema rejects under strict validation.
    assert PromptResponse(stop_reason="end_turn").stop_reason == "end_turn"
