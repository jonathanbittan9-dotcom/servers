from logging import getLogger

from fastapi import FastAPI, Request
from sqlalchemy import text

from app.core.db import SessionDep

log = getLogger(__name__)
app = FastAPI(title="practice API")


@app.get("/health")
def health(session: SessionDep):
    session.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}


@app.get("/info")
async def home(request: Request):
    return {
        "method": request.method,
        "url": str(request.url),
        "browser": request.headers.get("user-agent"),
        "you're_ip": request.client.host if request.client else None,
    }
