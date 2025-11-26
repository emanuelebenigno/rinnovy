from pydantic import BaseModel
from datetime import date

class Subscription(BaseModel):
    id: int | None = None
    name: str
    category: str  # Es: "Video", "Utility"
    amount: float
    frequency: str  # "monthly", "yearly", "quarterly"
    next_due_date: date
    user_id: int