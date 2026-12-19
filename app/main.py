from fastapi import FastAPI
from logging import exception, getLogger

log = getLogger(__name__)
app = FastAPI(title="practice API")


@app.get("/health")
async def health():
    return {"status": "ok"}
