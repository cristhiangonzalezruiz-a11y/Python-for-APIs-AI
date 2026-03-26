import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
import joblib

def main():
    print("Generando datos sintéticos para el entrenamiento...")
    # Generar 1000 muestras con 4 características aleatorias entre 0 y 100
    np.random.seed(42)
    X = np.random.uniform(0, 100, size=(1000, 4))
    
    # Regla simple: si la suma de las características > 200, clase 1, else 0
    # Agregamos algo de ruido
    suma = X.sum(axis=1)
    ruido = np.random.normal(0, 20, size=1000)
    y = ((suma + ruido) > 200).astype(int)
    
    print("Entrenando el modelo...")
    model = LogisticRegression()
    model.fit(X, y)
    
    print("Evaluando en entrenamiento (Accuracy):", model.score(X, y))
    
    model_path = "model.pkl"
    joblib.dump(model, model_path)
    print(f"Modelo guardado exitosamente en: {model_path}")

if __name__ == "__main__":
    main()
