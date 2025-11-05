from fastapi import FastAPI
from .routers import health, bi

app = FastAPI(title="BI Service", version="1.0.0")

# Routers
app.include_router(health.router)
app.include_router(bi.router)

# Raíz informativa
@app.get("/")
def root():
    return {
        "service": "bi-service",
        "endpoints": [
            {"GET": "/health"},
            {"GET": "/bi/summary"},
            {"GET": "/bi/transfers/daily?from=YYYY-MM-DD&to=YYYY-MM-DD"},
            {"GET": "/bi/users/top?limit=10"},
        ],
    }
