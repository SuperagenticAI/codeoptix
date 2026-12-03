"""Small ACP helpers built on acp.schema.

agent-client-protocol 1.x removed the ``text_block`` and ``update_agent_message``
helpers from the top-level ``acp`` package, so we build the schema objects directly.
"""

from acp.schema import AgentMessageChunk, TextContentBlock


def text_block(text: str) -> TextContentBlock:
    """Create a text content block."""
    return TextContentBlock(type="text", text=text)


def update_agent_message(content: TextContentBlock) -> AgentMessageChunk:
    """Wrap a content block in an agent message chunk update."""
    return AgentMessageChunk(session_update="agent_message_chunk", content=content)
