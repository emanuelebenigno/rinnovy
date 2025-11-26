from fastapi import FastAPI
from api import subscriptions, bills, auth

app = FastAPI(title="Rinnovy - Monitoraggio Spese Ricorrenti")

# Routers modulari per estensibilità
app.include_router(auth.router, prefix="/auth")
app.include_router(subscriptions.router, prefix="/subscriptions")
app.include_router(bills.router, prefix="/bills")