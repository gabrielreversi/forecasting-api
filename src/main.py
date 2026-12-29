from fastapi import FastAPI

from src.api.routes import router

app = FastAPI(
    title="Forecasting API",
    description="Prediction / forecasting API",
    version="0.1.0",
)

app.include_router(router)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
