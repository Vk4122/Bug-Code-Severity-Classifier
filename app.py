from fastapi import FastAPI
from pydantic import BaseModel
import joblib

# Create FastAPI app
app = FastAPI()

# Load saved model and TF-IDF vectorizer
model = joblib.load("severity_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# Define request format
class BugReport(BaseModel):
    text: str

# Home route
@app.get("/")
def home():
    return {"message": "Bug Severity Classifier API is running!"}

# Prediction route
@app.post("/predict")
def predict(report: BugReport):
    text_tfidf = tfidf.transform([report.text])
    prediction = model.predict(text_tfidf)[0]

    return {
        "severity": prediction
    }