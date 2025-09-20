# uvicorn main:app --reload --host 0.0.0.0

import uvicorn
import json
import sqlite3
import io
from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
import numpy as np
from PIL import Image
from fastapi.staticfiles import StaticFiles

MODEL_PATH = "./models/plant_disease_model.keras"
CLASSES_PATH = "./models/class_names.json"
DB_PATH = "./disease_library.db"
IMG_SIZE = (224, 224)

app = FastAPI(title="Plant Disease API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000", "http://10.123.141.225:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/images",StaticFiles(directory="static/images"),name="images")

try:
    model = tf.keras.models.load_model(MODEL_PATH)
    with open(CLASSES_PATH) as f:
        class_names = json.load(f)
except Exception as e:
    print(f"Error loading model or class names: {e}")
    model = None
    class_names = []

def dict_factory(cursor, row):
    fields = [column[0] for column in cursor.description]
    return {key: value for key, value in zip(fields, row)}


def preprocess_image(image_bytes):
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
    image = image.resize(IMG_SIZE)
    img_array = np.array(image) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    return img_array


@app.get("/ping")
async def ping():
    return {"status": "alive"}


@app.get("/api/library")
def get_disease_library(q: str = None):
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = dict_factory
        cursor = conn.cursor()

        query = "SELECT * FROM diseases"
        params = []
        if q:
            query += " WHERE disease_name LIKE ? OR plant_name LIKE ?"
            params.extend([f"%{q}%", f"%{q}%"])

        cursor.execute(query, params)
        diseases = cursor.fetchall()

        for disease in diseases:
            for key, value in disease.items():
                if isinstance(value, str) and value.startswith('['):
                    try:
                        disease[key] = json.loads(value)
                    except json.JSONDecodeError:
                        continue
        return diseases
    except Exception as e:
        return {"error": str(e)}
    finally:
        if conn:
            conn.close()


@app.post("/api/predict")
async def predict(file: UploadFile = File(...)):
    if not model:
        return {"error": "Model is not loaded."}

    image_bytes = await file.read()
    img_array = preprocess_image(image_bytes)

    prediction = model.predict(img_array)
    predicted_class_index = int(np.argmax(prediction[0]))
    predicted_class_name = class_names[int(predicted_class_index)]
    confidence = float(np.max(prediction[0]))

    disease_details = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = dict_factory
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM diseases WHERE name = ?", (predicted_class_name,))
        disease_details = cursor.fetchone()

        if disease_details:
            for key, value in disease_details.items():
                if isinstance(value, str) and value.startswith('['):
                    try:
                        disease_details[key] = json.loads(value)
                    except json.JSONDecodeError:
                        continue
    except Exception as e:
        print(f"Database error: {e}")
    finally:
        if conn:
            conn.close()

    return {
        "class": predicted_class_name,
        "confidence": round(confidence, 4),
        "details": disease_details
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)