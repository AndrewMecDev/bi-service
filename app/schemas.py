from pydantic import BaseModel
from typing import List, Optional

class HealthResponse(BaseModel):
    status: str

class SummaryKPIs(BaseModel):
    users: int
    accounts: int
    total_balance: float
    transfers: int
    transfers_amount: float

class DailyPoint(BaseModel):
    date: str  # YYYY-MM-DD
    count: int
    amount: float

class DailySeries(BaseModel):
    from_date: str
    to_date: str
    points: List[DailyPoint]

class TopUser(BaseModel):
    username: str
    total_transferred: float

class TopUsersResponse(BaseModel):
    limit: int
    items: List[TopUser]

class ErrorMessage(BaseModel):
    detail: str