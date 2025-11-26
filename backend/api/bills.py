from fastapi import APIRouter
from models.bill import Bill

router = APIRouter()

@router.get("/")
async def list_bills():
    # Stub: lista vuota, implementeremo DB dopo
    return []

@router.post("/")
async def add_bill(bill: Bill):
    # Stub: salva bolletta, ritorna bill (mock)
    return bill