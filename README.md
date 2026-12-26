
# CiteDoc

A document Question Answering API powered by
Retrieval-Augmented Generation (RAG).

## Tech Stack

- Python
- FastAPI
- Pydantic v2
- PostgreSQL
- pgvector
- Redis
- ARQ
- Gemini API

## Prerequisites

- Python 3.12+
- Git
- Docker Desktop (required from Step 2)

## Local Development

### 1. Create virtual environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

### 3. Configure environment

```powershell
Copy-Item .env.example .env
```

### 4. Start API

```powershell
uvicorn app.main:app --reload
```

API:
http://127.0.0.1:8000

Swagger documentation:
http://127.0.0.1:8000/docs

Health endpoint:
http://127.0.0.1:8000/health

## Run Tests

```powershell
pytest -q
```

## Code Quality

```powershell
ruff check .
ruff format --check .
```
