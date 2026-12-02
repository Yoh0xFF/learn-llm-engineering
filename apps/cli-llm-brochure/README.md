# Generate Brochure

Scrape the given website and generate a summary brochure using an LLM.

## Usage

From the workspace root:

```bash
uv run --package cli-llm-brochure cli-llm-brochure "Toptal" https://www.toptal.com
```

Requires `OPENAI_API_KEY` in the workspace root `.env`.
