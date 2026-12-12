from fastapi import FastAPI, HTTPException

from app.db import check_connection

app = FastAPI(title="RAG Platform")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/health/db")
def health_db():
    try:
        ok = check_connection()
    except Exception:
        raise HTTPException(status_code=503, detail="Database unreachable")
    if not ok:
        raise HTTPException(status_code=503, detail="Database check failed")
    return {"status": "ok", "database": "connected"}