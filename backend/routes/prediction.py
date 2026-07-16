from fastapi import APIRouter
from services.prediction_service import predict

router = APIRouter(
    prefix="/predict",
    tags=["Prediction"]
)

@router.get("/")
def prediction():

    return predict()