# AI Agents API

A small FastAPI app that serves AI agents over HTTP, with one example agent that searches the web using OpenAI and DuckDuckGo.

- For Python developers who want a starting point for putting agents behind an API.
- Built with FastAPI, uvicorn and [phidata](https://github.com/phidatahq/phidata).

Status: experiment, not maintained.

## Quick start

Needs Python 3.10+ and [Poetry](https://python-poetry.org/docs/#installation).

```bash
cp .env.example .env          # then set OPENAI_API_KEY in .env
poetry install
poetry run python3 -m src.main
```

The API runs on port 8080.
Open `http://localhost:8080/docs` for the interactive API docs.

## Usage

Example endpoints:

- `GET /example/param/{param}`: path parameter example.
- `GET /example/param?query=...`: query parameter example.
- `GET /example/web_agent?prompt=...`: asks a web search agent (gpt-4o with DuckDuckGo) and returns its answer with sources.

To add your own endpoints, create a router in `src/fastapi/` and register it in `src/main.py`.
See the [development guide](docs/development.md).

### Docker

The `Dockerfile` has a `runtime` target that starts the API and a `test` target that runs pytest.

## Docs

- [Development guide](docs/development.md): project layout, adding routes, environment variables, example code
