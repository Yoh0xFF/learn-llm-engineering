# Learn LLM Engineering

Small Python apps for learning how to build with LLMs, organised as a single [uv workspace](https://docs.astral.sh/uv/concepts/projects/workspaces/).

## Apps

| App | Description |
| --- | --- |
| [cli-brochure-ai-generator](apps/cli-brochure-ai-generator) | Scrape a company website and generate a brochure, streamed as Markdown |
| [cli-call-ai](apps/cli-call-ai) | Call an LLM with the OpenAI SDK: a simple message and a system prompt |
| [web-airline-ai-assistant](apps/web-airline-ai-assistant) | Chat with an OpenAI assistant in the browser (Gradio): streamed replies that keep the conversation history |

## Setup

Requirements: [uv](https://docs.astral.sh/uv/) and `make`. uv installs the right Python version (see `.python-version`) for you.

```bash
make sync
```

```bash
cp .env.example .env
```

Then put your real `OPENAI_API_KEY` in `.env`. It is gitignored; never commit it.

## Running an app

From the workspace root, select the app with `--package`:

```bash
uv run --package cli-brochure-ai-generator cli-brochure-ai-generator "Toptal" https://www.toptal.com
```

Each app loads the root `.env` itself (via `python-dotenv`), so it also works when started from an IDE.

## Development

Run `make` to list all commands. The main ones:

| Command | What it does |
| --- | --- |
| `make sync` | Install all apps and dev tools into `.venv` |
| `make format` | Format code and apply safe lint fixes (Ruff) |
| `make check` | Lint, type-check (mypy), check dependencies (deptry), check `uv.lock` |
| `make test` | Run tests (pytest) |
| `make clean` | Remove caches |

Run `make check` before committing.

## Project structure

```
.
├── apps/               # runnable apps, one uv project each
│   ├── cli-brochure-ai-generator/
│   ├── cli-call-ai/
│   └── web-airline-ai-assistant/
├── packages/           # shared libraries (none yet)
├── .env.example        # environment variables the apps need
├── Makefile            # dev commands
├── pyproject.toml      # workspace members, dev tools, Ruff config
└── uv.lock             # one lockfile for the whole workspace
```

All apps share one `.venv` and one `uv.lock`. Each app still declares its own dependencies in its `pyproject.toml`; `make check` (deptry) catches imports an app forgot to declare.

## Adding an app

```bash
uv init --package apps/my-app
```

uv adds the app to the workspace members in the root `pyproject.toml`. Then:

- delete `apps/my-app/.python-version` if uv created one, so the root version applies;
- add dependencies with `uv add --package my-app <package>`;
- run it with `uv run --package my-app my-app`.

For shared code, create a library with `uv init --lib packages/<name>` and add it to an app with `uv add --package my-app <name>`.
