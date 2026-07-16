import os
import sys

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ----------------------------------------
# Add backend folder to Python path
# ----------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

# ----------------------------------------
# Import Routes
# ----------------------------------------
from routes.dashboard import router as dashboard_router
from routes.transactions import router as transaction_router
from routes.alerts import router as alerts_router
from routes.investigation import router as investigation_router
from routes.prediction import router as prediction_router

# ----------------------------------------
# Create FastAPI App
# ----------------------------------------
app = FastAPI(
    title="SentinelAI API",
    description="AI-Driven Correlation of Cybersecurity Telemetry & Transactional Behaviour",
    version="1.0.0"
)

# ----------------------------------------
# Enable CORS
# ----------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ----------------------------------------
# Register Routes
# ----------------------------------------
app.include_router(dashboard_router)
app.include_router(transaction_router)
app.include_router(alerts_router)
app.include_router(investigation_router)
app.include_router(prediction_router)

# ----------------------------------------
# Home API
# ----------------------------------------
@app.get("/", tags=["Home"])
def home():
    return {
        "project": "SentinelAI",
        "status": "Backend Running",
        "version": "1.0.0",
        "message": "Welcome to SentinelAI 🚀"
    }