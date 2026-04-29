# 1. Usamos una imagen de Python ligera
FROM python:3.9-slim

# 2. Definimos dónde vivirá el código dentro del contenedor
WORKDIR /app

# 3. Copiamos los archivos de configuración e instalamos librerías
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copiamos el código de la API
COPY main.py .

# 5. Comando para iniciar la API cuando el contenedor despierte
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]