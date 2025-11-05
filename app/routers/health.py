from fastapi import APIRouter
from ..schemas import HealthResponse
from ..db import db_healthcheck

router = APIRouter(tags=["health"])

@router.get("/health", response_model=HealthResponse)
async def health():
    ok = db_healthcheck()
    return {"status": "ok" if ok else "degraded"}



