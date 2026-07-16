from fastapi import APIRouter
from services.transaction_service import get_transactions

router = APIRouter(
    prefix="/transactions",
    tags=["Transactions"]
)

@router.get("/")
def transactions():
    return get_transactions()