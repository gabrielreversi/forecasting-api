"""Model stub — replace with the real forecasting logic."""


class Predictor:
    def forecast(self, values: list[float], horizon: int) -> list[float]:
        # Placeholder: repeats the historical mean over the requested horizon
        if not values:
            return [0.0] * horizon
        mean = sum(values) / len(values)
        return [mean] * horizon
