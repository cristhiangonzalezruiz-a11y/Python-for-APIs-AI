from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from schemas import PredictionRequest, PredictionResponse
import random
import joblib
import numpy as np
import warnings

# Ignorar advertencias de scikit-learn si faltan feature names
warnings.filterwarnings("ignore", category=UserWarning)

# Intentar cargar el modelo al iniciar
try:
    model = joblib.load("model.pkl")
except Exception as e:
    model = None
    print(f"Advertencia: No se pudo cargar el modelo. Error: {e}")

app = FastAPI(
    title="API de Datos con IA",
    description="API REST para servir predicciones de un modelo de Machine Learning",
    version="1.0.0"
)

# Configurar CORS para permitir que el Frontend se comunique con la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas las orígenes. En prod, especificar dominio real.
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos los métodos (GET, POST, etc.)
    allow_headers=["*"],  # Permite todos los headers
)

@app.get("/")
def read_root():
    return {"message": "¡Bienvenido a la API de Datos con IA! Visita /docs para ver la documentación."}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    if model is None:
        # Fallback a predicción simulada si no hay modelo
        prediction_val = random.choice([0, 1])
        probability_val = round(random.uniform(0.5, 0.99), 2)
    else:
        # Extraer características
        features = np.array([[
            request.feature_1,
            request.feature_2,
            request.feature_3,
            request.feature_4
        ]])
        
        # Realizar predicción con el modelo
        prediction_val = int(model.predict(features)[0])
        # Probabilidad de la clase predicha
        probability_val = round(float(model.predict_proba(features)[0][prediction_val]), 2)
    
    return PredictionResponse(
        prediction=prediction_val,
        probability=probability_val
    )
