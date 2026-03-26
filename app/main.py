# load packages
import joblib
from typing import List
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel, conlist

# load model
@app.on_event("startup")
def load_model():
    # Load classifier
    global model
    model = joblib.load("models/model.joblib")

# instantiate app
app = FastAPI("Rock vs Mine Prediction")

# define Body Model
class Item(BaseModel):
    batches: List[conlist(item_type=float, min_items=60, max_items=60)]

# define endpoints
@app.get("/")
def home():
    return {"message": "Your model is live, you can now make predictions."}

@app.post("/predict")
def predict(item: Item):
    batches = item.batches
    x = np.array(batches, dtype=float)
    predictions = model.predict(x).tolist()
    prediction_msg = {"predictions": predictions}
    return prediction_msg


# fastapi dev main.py
