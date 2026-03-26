# Usar la imagen oficial ligera de Python 3.11 recomendada
FROM python:3.11.9-slim-bookworm

# Establecer nuestro directorio de trabajo dentro del contenedor
WORKDIR /app

# Copiar el archivo de dependencias
COPY requirements.txt .

# Instalar las dependencias (el flag --no-cache-dir ayuda a que la imagen sea más pequeña)
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del código (incluyendo main.py y schemas.py) al contenedor
COPY . .

# Exponer el puerto donde se ejecutará nuestra API FastAPI
EXPOSE 8000

# Comando para ejecutar la API usando uvicorn
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
