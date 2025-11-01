from fastapi import FastAPI
from pydantic import BaseModel
import joblib
from features import extract_features

app = FastAPI(title="AI Detector API")

# Load model at startup
clf = joblib.load("ai_detector_model_final.pkl")

class CodeInput(BaseModel):
    code: str

@app.post("/predict")
def predict_code(data: CodeInput):
    js_code = data.code
    features = extract_features(js_code)
    prob = clf.predict_proba([features])[0]  # [Human, AI]
    ai_prob = prob[1] * 100
    human_prob = prob[0] * 100
    pred = "AI" if ai_prob > human_prob else "Human"

    return {
        "prediction": pred,
        "human_probability": round(human_prob, 2),
        "ai_probability": round(ai_prob, 2)
    }

@app.get("/")
def root():
    return {"message": "AI Detection Model API is running!"}
