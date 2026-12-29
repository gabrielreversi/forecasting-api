# Forecasting API

Prediction / forecasting API built with FastAPI.

## Structure

```
forecasting-api/
├── data/           # raw / processed data
├── notebooks/      # exploration
├── models/         # trained artifacts
├── src/
│   ├── api/        # HTTP routes
│   ├── model/      # inference logic
│   ├── services/   # orchestration
│   ├── infra/      # I/O and integrations
│   └── schemas/    # request/response (Pydantic)
├── tests/
├── Dockerfile
└── compose.yaml
```

## Setup

```bash
poetry install --with dev,notebook
```

## Run

```bash
poetry run uvicorn src.main:app --reload
```

- Health: `GET /health`
- Prediction: `POST /v1/predict`
- Docs: `http://127.0.0.1:8000/docs`

## Docker

```bash
docker compose up --build
```

## Tests

```bash
poetry run pytest
```
