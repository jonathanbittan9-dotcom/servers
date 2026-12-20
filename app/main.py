from logging import getLogger

from fastapi import FastAPI, Request

log = getLogger(__name__)
app = FastAPI(title="practice API")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/info")
async def home(request: Request):
    return {
        "method": request.method,
        "url": str(request.url),
        "browser": request.headers.get("user-agent"),
        "you're_ip": request.client.host if request.client else None,
    }
