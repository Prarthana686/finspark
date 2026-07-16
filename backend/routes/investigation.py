from fastapi import APIRouter
from services.investigation_service import get_investigation

router = APIRouter(
    prefix="/investigation",
    tags=["Investigation"]
)

@router.get("/")
def investigation():

    return get_investigation()