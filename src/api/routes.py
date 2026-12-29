from fastapi import APIRouter

from src.schemas.forecast import ForecastRequest, ForecastResponse
from src.services.forecast import ForecastService

router = APIRouter(prefix="/v1", tags=["forecast"])
_service = ForecastService()


@router.post("/predict", response_model=ForecastResponse)
def predict(payload: ForecastRequest) -> ForecastResponse:
    return _service.predict(payload)
