from pydantic import BaseModel, Field


class ForecastRequest(BaseModel):
    series_id: str = Field(..., description="Time series identifier")
    horizon: int = Field(default=7, ge=1, le=365, description="Steps ahead")
    values: list[float] = Field(..., min_length=1, description="Series history")


class ForecastResponse(BaseModel):
    series_id: str
    horizon: int
    predictions: list[float]
