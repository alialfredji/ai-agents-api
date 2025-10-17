# AI Agents API

A FastAPI-based API for AI agents with OpenAI integration.

## Prerequisites

- Python 3.10 or higher
- [Poetry](https://python-poetry.org/docs/#installation)

## Setup

1. Install poetry:
```bash
curl -sSL https://install.python-poetry.org | python3 -
```

2. Verify Python version (must be 3.10 or higher):
```bash
python --version
```

3. Create environment file:
```bash
cp .env.example .env
```

4. Add your OpenAI API key to `.env`:
```bash
OPENAI_API_KEY=your_api_key_here
```

5. Install dependencies:
```bash
poetry install
```

6. Run the application:
```bash
poetry run python3 -m src.main
```

The API will be running on `http://0.0.0.0:8080`. You can access the interactive API documentation at `http://0.0.0.0:8080/docs`.

## Development Guide

### Project Structure
```
ai-agents-api/
├── src/
│   ├── fastapi/
│   │   ├── client.py        # FastAPI app configuration
│   │   └── example_route.py # Example route implementations
│   ├── config.py            # Environment configuration
│   └── main.py             # Application entry point
├── .env                    # Environment variables (git-ignored)
├── .env.example           # Template for environment variables
└── pyproject.toml         # Poetry dependencies
```

### Adding New Routes

1. Create a new route file in `src/fastapi/`:
```python
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/your-endpoint", tags=["Your Tag"])

@router.get("/")
async def get_example():
    return {"message": "Hello World"}
```

2. Register the route in `main.py`:
```python
from src.fastapi.your_route import router as your_router

def main():
    fast_api_client.add_route(your_router)
```

### Environment Variables

1. Add new variables to `.env.example`:
```plaintext
OPENAI_API_KEY=your_api_key_here
NEW_VARIABLE=default_value
```

2. Add the variable to `src/config.py`:
```python
NEW_VARIABLE = os.getenv("NEW_VARIABLE")
```

3. Use in your code:
```python
from src.config import NEW_VARIABLE
```

### API Documentation

The API uses FastAPI's automatic documentation generation. You can access:
- Swagger UI: `http://0.0.0.0:8080/docs`
- ReDoc: `http://0.0.0.0:8080/redoc`

### Example Endpoints

The project includes example endpoints demonstrating different FastAPI features:

1. Path Parameters:
```python
@router.get("/param/{param}")
async def get_example(param: str):
    return {"message": f"Hello, {param}!"}
```

2. Query Parameters:
```python
@router.get("/param")
async def get_examples(query: Optional[str] = Query(None)):
    return {"message": f"Hello, {query}!"}
```

3. AI Agent Integration:
```python
@router.get("/web_agent")
async def get_web_agent(prompt: str):
    # See example_route.py for full implementation
```

## Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
  - [Path Parameters](https://fastapi.tiangolo.com/tutorial/path-params/)
  - [Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)
  - [Request Body](https://fastapi.tiangolo.com/tutorial/body/)
  - [Dependencies](https://fastapi.tiangolo.com/tutorial/dependencies/)

- [Poetry Documentation](https://python-poetry.org/docs/)
  - [Managing Dependencies](https://python-poetry.org/docs/managing-dependencies/)
  - [Configuration](https://python-poetry.org/docs/configuration/)

## Development

### Creating a New Project
To create a new poetry project:
```bash
poetry new ai-agents-api
```

### Adding Dependencies
To add new dependencies:
```bash
poetry add fastapi
poetry add uvicorn
poetry add phidata openai duckduckgo-search
```

### Running Tests
```bash
poetry run pytest
```