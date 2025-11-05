from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, Query
from ..schemas import SummaryKPIs, DailySeries, TopUsersResponse, ErrorMessage
from ..deps import get_db
from .. import crud

router = APIRouter(prefix="/bi", tags=["bi"])

@router.get("/summary", response_model=SummaryKPIs)
def get_summary(db=Depends(get_db)):
    return crud.fetch_summary(db)

@router.get("/transfers/daily", response_model=DailySeries, responses={400: {"model": ErrorMessage}})
def get_transfers_daily(
    from_: str = Query(alias="from", description="YYYY-MM-DD"),
    to: str = Query(description="YYYY-MM-DD"),
    db=Depends(get_db),
):
    try:
        f = datetime.strptime(from_, "%Y-%m-%d").date()
        t = datetime.strptime(to, "%Y-%m-%d").date()
        if f > t:
            raise ValueError("'from' no puede ser mayor que 'to'")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    points = crud.fetch_transfers_daily(db, f, t)
    return {"from_date": f.strftime("%Y-%m-%d"), "to_date": t.strftime("%Y-%m-%d"), "points": points}

@router.get("/users/top", response_model=TopUsersResponse, responses={400: {"model": ErrorMessage}})
def get_users_top(limit: int = Query(10, ge=1, le=100), db=Depends(get_db)):
    items = crud.fetch_top_users(db, limit)
    return {"limit": limit, "items": items}