from fastapi import APIRouter
from models.subscription import Subscription

router = APIRouter()

@router.get("/")
async def list_subscriptions():
    # Stub: torna list vuota, aggiungeremo DB dopo
    return []

@router.post("/")
async def add_subscription(sub: Subscription):
    # Stub: salva abbonamento, ritorna sub (mock)
    return sub