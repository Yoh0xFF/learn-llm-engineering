# Call LLM

Demonstrate how to call an LLM using the OpenAI SDK.

The app sends two chat completion requests and prints each reply:

1. A single user message (a first "hello" to the model).
2. A system prompt plus a user question (simple math).

## Usage

From the workspace root:

```bash
uv run --package cli-call-ai cli-call-ai
```

Requires `OPENAI_API_KEY` in the workspace root `.env`.
