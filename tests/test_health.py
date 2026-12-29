from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_predict() -> None:
    response = client.post(
        "/v1/predict",
        json={
            "series_id": "demo",
            "horizon": 3,
            "values": [1.0, 2.0, 3.0],
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["series_id"] == "demo"
    assert body["horizon"] == 3
    assert len(body["predictions"]) == 3
