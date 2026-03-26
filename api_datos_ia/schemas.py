from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    feature_1: float = Field(..., ge=0.0, le=100.0, description="Valor de la característica 1 (0 a 100)")
    feature_2: float = Field(..., ge=0.0, le=100.0, description="Valor de la característica 2 (0 a 100)")
    feature_3: float = Field(..., ge=0.0, le=100.0, description="Valor de la característica 3 (0 a 100)")
    feature_4: float = Field(..., ge=0.0, le=100.0, description="Valor de la característica 4 (0 a 100)")

class PredictionResponse(BaseModel):
    prediction: int = Field(..., description="Clase predicha por el modelo")
    probability: float = Field(..., description="Probabilidad o confianza de la predicción")
