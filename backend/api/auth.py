from fastapi import APIRouter

router = APIRouter()

@router.post("/login")
async def login():
    # Stub semplice, da ampliare
    return {"msg": "Autenticazione non implementata"}