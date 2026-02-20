from fastapi import FastAPI
from models import UserData
from risk_engine import calculate_risk

app = FastAPI()

@app.post("/analyze")
def analyze_user(data: UserData):
    risk_score = calculate_risk(data)

    return {
        "email": data.email,
        "risk_score": risk_score,
        "risk_level": "High" if risk_score > 60 else "Medium" if risk_score > 30 else "Low"
    }
