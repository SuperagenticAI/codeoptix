# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

### Changed

### Deprecated

### Removed

### Fixed

### Security

## [0.1.8] - 2026-12-28

### Fixed
- Fixed `CodeOptiXAgent.prompt()` building an invalid `PromptResponse(stop_reason="error")` when no client is connected, which raised a pydantic `ValidationError`. It now raises an ACP `RequestError` (internal error, -32603).

### Changed
- Refreshed `uv.lock` for `agent-client-protocol` 1.2.0 (strict local schema validation by default, schema-v1.39.1), `anthropic` 2.25.0, `openai` 3.76.1, and `litellm` 1.115.1, plus transitive updates. Test suite verified against the new versions.

## [0.1.7] - 2026-12-22

### Fixed
- Fixed `create_llm_client()` raising `TypeError` for Anthropic, OpenAI, and Google providers by accepting and storing `model` on `AnthropicClient`, `OpenAIClient`, `GoogleClient`, and `OllamaClient`, and using it as the default in `chat_completion()`.

### Changed
- Updated Anthropic defaults and available models to Claude 5.6 (`claude-opus-5-6`, `claude-sonnet-5-6`) across `AnthropicClient`, `create_llm_client()`, `ClaudeCodeAdapter`, and `LLMConfig`, matching `anthropic` 2.24.0 and Claude Code 2.1.354.
- Updated `create_llm_client()` default models for OpenAI (`gpt-5.2`) and Google (`gemini-2.5-flash`) to match client defaults.
- Refreshed `uv.lock`: `anthropic` 2.23.0 to 2.24.0, plus transitive updates (`boto3`/`botocore` 1.45.6, `s3transfer` 0.19.5, `hyperframe` 6.2.1).

## [0.1.6] - 2026-12-21

### Changed
- Updated `CodexAdapter` to use the stable `codex exec --json` flag instead of the legacy `--experimental-json` alias.
- Updated default Gemini model in `GoogleClient` and `GeminiCLIAdapter` from deprecated `gemini-2.0-flash-exp` to `gemini-2.5-flash`.
- Refreshed `uv.lock`: anthropic 2.16.0 to 2.23.0, openai 3.63.0 to 3.74.1, google-genai 3.7.0 to 3.12.0, litellm 1.112.1 to 1.114.2, plus transitive updates. `gepa` stays at 0.1.4 and `agent-client-protocol` stays at 1.1.0.

## [0.1.5] - 2026-12-03

### Changed
- Refreshed `uv.lock`: agent-client-protocol 0.7.0 to 1.1.0, litellm 1.80.11 to 1.112.1, anthropic 0.75.0 to 2.16.0, openai 2.14.0 to 3.63.0, google-genai 1.56.0 to 3.7.0, plus transitive updates. `gepa` stays at 0.1.4 (still latest).

### Fixed
- Compatible with agent-client-protocol 1.x, which removed `text_block` and `update_agent_message` from the top-level `acp` package. CodeOptiX now builds these from `acp.schema` (works on 0.7 and 1.x). Fresh installs previously failed to import the CLI and ACP modules.

## [0.1.4] - 2026-09-10

### Changed
- Upgraded GEPA dependency from `gepa==0.0.22` to `gepa==0.1.4`.
  CodeOptiX continues to use GEPA's `InstructionProposalSignature` for reflective
  prompt proposals. GEPA 0.1.x renames default template placeholders to
  `<curr_param>` and `<side_info>` (from `<curr_instructions>` /
  `<inputs_outputs_feedback>`). Custom `prompt_template` configs must use the
  new placeholders. The MinimalGEPAProposer LLM wrapper now accepts both string
  prompts and multimodal message lists to match GEPA 0.1.x LanguageModel.

## [0.1.3] - 2025-12-27

### Added
- Ollama integration demo script (`examples/ollama_demo.py`) showcasing working local evaluations
- Updated documentation highlighting Ollama integration fixes

### Fixed
- **Ollama Integration**: Fixed Ollama models to properly generate code and provide meaningful evaluation scores instead of always returning 100%. Now uses Ollama's chat API for better conversation handling and includes working demo script.

## [0.1.2] - 2025-12-26

### Added
- Initial release of CodeOptiX
- GEPA optimization engine
- Bloom evaluation framework
- Built-in behaviors: insecure-code, vacuous-tests, plan-drift
- Support for multiple coding agents (Claude Code, Codex, Gemini CLI)
- Multi-provider LLM support (OpenAI, Anthropic, Google, Ollama)
- CI/CD integration
- Comprehensive documentation and examples

## [0.1.0] - 2025-12-26

### Added
- Project initialization
