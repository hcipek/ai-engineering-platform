# AI Engineering API

[![CI](https://github.com/hcipek/ai-engineering-week1/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/hcipek/ai-engineering-week1/actions/workflows/ci.yml)

A FastAPI-based LLM API supporting multiple providers through a shared provider interface.

Currently supported providers:
- OpenAI
- Anthropic Claude

The project uses a provider abstraction and application lifecycle management to keep provider implementations interchangeable and their resources properly managed.

## Architecture

The application is organized around a shared `LLMProvider` protocol.

- **Providers:** OpenAI and Claude implement the common provider interface.
- **Provider factory:** Selects and creates the configured provider.
- **Application lifecycle:** Creates the provider at startup and closes its client at shutdown.
- **Dependency injection:** Makes the application-scoped provider available to API routes.
- **Error handling:** Converts provider errors into a consistent HTTP 502 response.

This structure provides a foundation for adding further LLM capabilities without coupling API routes to a specific provider.

## Roadmap

| Stage | Focus | Status |
|---|---|---|
| Stage 1 | LLM Foundation & Provider Lifecycle | Completed |
| Stage 2 | Structured Outputs | Planned |
| Stage 3 | Tool Calling | Planned |
| Stage 4 | Streaming | Planned |
| Stage 5 | Embeddings & RAG | Planned |
| Stage 6 | Agent Engineering | Planned |
| Stage 7 | Production AI Engineering | Planned |

## Requirements

- Python 3.15
- API key for at least one supported provider

## Setup

Clone the repository:

```bash
git clone https://github.com/hcipek/ai-engineering-week1.git
cd ai-engineering-week1
```

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements-dev.txt
```

## Configuration

Create a `.env` file in the project root.

Example using OpenAI:

```env
LLM_PROVIDER=openai

LLM_PROVIDERS__OPENAI__API_KEY=your-openai-api-key
LLM_PROVIDERS__OPENAI__MODEL=your-openai-model

LLM_PROVIDERS__CLAUDE__API_KEY=your-anthropic-api-key
LLM_PROVIDERS__CLAUDE__MODEL=your-claude-model
```

To use Claude, set:

```env
LLM_PROVIDER=claude
```

Only the credentials for the selected provider are needed to make requests. Never commit API keys or the `.env` file.

## Run the application

Start the development server:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- Health check: `http://127.0.0.1:8000/health`
- Swagger UI: `http://127.0.0.1:8000/docs`

## API

### Chat

`POST /api/v1/chat`

Request:

```json
{
  "message": "Hello, how are you?"
}
```

Response:

```json
{
  "answer": "I'm doing well, thank you!",
  "model": "your-model-name"
}
```

Invalid messages return HTTP 422. Provider failures return HTTP 502.

## Tests and Code Quality

Run tests with coverage:

```bash
pytest --cov=app --cov-report=term-missing --cov-fail-under=80
```

Run Ruff:

```bash
ruff check app tests
ruff format --check app tests
```

The GitHub Actions workflow runs Ruff and the test suite on pull requests targeting `main` and pushes to `main`. The test suite must maintain at least 80% coverage.
