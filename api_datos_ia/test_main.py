from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "¡Bienvenido a la API de Datos con IA! Visita /docs para ver la documentación."}

def test_predict_success():
    payload = {
        "feature_1": 50.5,
        "feature_2": 25.0,
        "feature_3": 10.0,
        "feature_4": 99.9
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "prediction" in data
    assert "probability" in data
    assert data["prediction"] in [0, 1]
    assert 0.0 <= data["probability"] <= 1.0

def test_predict_validation_error():
    # Enviamos un valor fuera del rango permitido (mayor a 100)
    payload = {
        "feature_1": 150.0,  # Esto debería fallar la validación ge=0.0, le=100.0
        "feature_2": 25.0,
        "feature_3": 10.0,
        "feature_4": 99.9
    }
    response = client.post("/predict", json=payload)
    assert response.status_code == 422  # Unprocessable Entity
