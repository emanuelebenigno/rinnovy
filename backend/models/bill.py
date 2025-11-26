from pydantic import BaseModel
from datetime import date

class Bill(BaseModel):
    id: int | None = None
    name: str
    amount: float
    due_date: date
    user_id: int
    paid: bool = False