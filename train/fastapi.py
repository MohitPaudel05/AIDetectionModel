# Minimal FastAPI wrapper for the predictor
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from model import predict_js_code

app = FastAPI()
clf = joblib.load(r"D:\jsmodelTraining\ai_detector_model_final.pkl")

class CodeRequest(BaseModel):
    js_code: str

@app.post("/predict")
def predict_code(request: CodeRequest):
    js_code = request.js_code
    try:
        pred, human_prob, ai_prob = predict_js_code(js_code, clf)
    except TypeError:
        pred, human_prob, ai_prob = predict_js_code(js_code)
    return {"prediction": pred, "human_prob": float(human_prob), "ai_prob": float(ai_prob)}
