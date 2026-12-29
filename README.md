# Forecasting API

A machine learning API that forecasts monthly car sales by store and car model.

## Business problem

The company sells cars through a network of stores. It wants more reliable sales forecasts for the coming months, based on its historical sales data.

The company's current forecasting process has a high error rate, so the business does not trust its predictions. These errors lead to excess inventory: too many cars sit in stock, which raises costs, and some of them lose value through depreciation.

## Goal

Build a machine learning model that reduces forecast error and gives the business better visibility into future demand. More accurate forecasts help the company plan inventory closer to actual sales.

The model will predict monthly sales for the next 4 months for each combination of store (`cd_store`) and car model (`group_model`).

## Current status

- The FastAPI serving structure and Docker setup are in place.
- An exploratory analysis of the historical sales data has been completed.
- The prediction endpoint still uses a placeholder. The machine learning model is the next step.

## Structure

```text
forecasting-api/
├── src/
│   ├── main.py     # FastAPI application
│   ├── api/        # HTTP routes
│   ├── model/      # inference logic
│   ├── services/   # orchestration
│   ├── infra/      # I/O and integrations
│   └── schemas/    # request/response (Pydantic)
├── models/         # trained artifacts
├── tests/
├── Dockerfile
└── compose.yaml
```

The sales data and the analysis notebook are kept locally and are not part of this repository.

## Setup

```bash
poetry install --with dev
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

## CI

The GitHub Actions workflow in `.github/workflows/ci.yml` runs on pushes to `main` and on pull requests. It runs the tests, builds the Docker image, and checks that the container responds on `/health`.
