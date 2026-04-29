from fastapi import FastAPI
import joblib
import pandas as pd
from google.cloud import storage
import os

app = FastAPI()

# 1. Función para descargar el modelo del bucket al iniciar la API
def download_model():
    bucket_name = "modelo-taxi-tu-manuel-2026"
    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob('v1/model.joblib')
    blob.download_to_filename('model.joblib')

# Cargamos el modelo globalmente
download_model()
model = joblib.load('model.joblib')

@app.get("/")
def home():
    return {"message": "API de Predicción de Propinas activa"}

@app.post("/predict")
def predict(data: dict):
    # Convertimos el JSON que llega en un DataFrame
    df_input = pd.DataFrame([data])
    
    # Hacemos la predicción
    prediction = model.predict(df_input)
    
    return {"high_tip_prediction": int(prediction[0])}