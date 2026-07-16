import os
from utils.data_loader import load_json

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def get_dashboard():
    users = load_json(
        os.path.join(BASE_DIR, "data", "users.json")
    )

    return {
        "risk_score": 96,
        "confidence": 98,
        "alerts": 7,
        "transactions": 4580,
        "quantum_risk": "Medium",
        "system_status": "Secure",
        "users": users
    }