from src.model.predictor import Predictor
from src.schemas.forecast import ForecastRequest, ForecastResponse


class ForecastService:
    def __init__(self, predictor: Predictor | None = None) -> None:
        self._predictor = predictor or Predictor()

    def predict(self, request: ForecastRequest) -> ForecastResponse:
        predictions = self._predictor.forecast(
            values=request.values,
            horizon=request.horizon,
        )
        return ForecastResponse(
            series_id=request.series_id,
            horizon=request.horizon,
            predictions=predictions,
        )
