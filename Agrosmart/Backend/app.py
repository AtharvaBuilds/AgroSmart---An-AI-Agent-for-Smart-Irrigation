from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="AgroSmart AI Agent API")

# Allows your frontend (at port 5500) to communicate with this backend
origins = [
    "http://localhost:5500",
    "http://127.0.0.1:5500",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Defines the structure of the incoming data from the web form
class InputData(BaseModel):
    soil: float
    temp: float
    hum: float
    rain: float

# --- Model Loading ---
# This code runs once when the server starts
print("Loading model...")
# It loads the model file created by train.py
bundle = joblib.load("model.joblib")
model = bundle["model"]
feature_cols = bundle["feature_cols"]
print("Model loaded. Features expected by model:", feature_cols)

# A simple root endpoint to check if the API is running
@app.get("/")
def root():
    return {"status": "AgroSmart API running"}

# --- Prediction Endpoint ---
# This is where the magic happens
@app.post("/predict")
def predict(data: InputData):
    """Receives data from the frontend and returns a model prediction."""
    try:
        # 1. Create a list of the features in the exact same order as they were trained.
        #    The new train.py trains on ['Soil Moisture', 'Temperature', 'Soil Humidity', 'rainfall'].
        features = [data.soil, data.temp, data.hum, data.rain]
        
        # 2. Convert the list into a 2D numpy array, which the model expects.
        x = np.array([features])

        # 3. Get the prediction from the model.
        pred = int(model.predict(x)[0])
        
        # 4. (Optional) Get the prediction probability if the model supports it.
        prob = None
        if hasattr(model, "predict_proba"):
            prob = float(model.predict_proba(x).max())

        # 5. Return the final result in a JSON format.
        return {"prediction": "ON" if pred == 1 else "OFF", "probability": prob}

    except Exception as e:
        # If anything goes wrong, return a clear error message.
        print(f"!!! AN ERROR OCCURRED DURING PREDICTION: {e}")
        return {"error": str(e)}

