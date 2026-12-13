from fastapi import FastAPI, File, HTTPException, UploadFile

from app.db import check_connection
from app.pdf import extract_pages

MAX_UPLOAD_BYTES = 20 * 1024 * 1024
app = FastAPI(title="RAG Platform")


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/health/db")
def health_db():
    try:
        ok =check_connection()
    except Exception:
        raise HTTPException(status_code=503, detail="Database unreachable")
    if not ok:
        raise HTTPException(status_code=503, detail="Database check failed")
    return {"status": "ok", "database": "connected"}

@app.post("/documents")
async def upload_document(file: UploadFile = File(...)):
    if not(file.filename or "").lower().endswith(".pdf"):
        raise HTTPException (status_code=400, detail="File type not supported")

    data = await file.read()
    if len(data) > MAX_UPLOAD_BYTES:
        raise HTTPException (status_code=400, detail="File too large")

    try:
        pages = extract_pages(data)
    except Exception:
        raise HTTPException (status_code=400, detail="could not read this pdf")

    return {
        "filename": file.filename,
        "pages": len(pages),
        "characters": sum(len(p["text"]) for p in pages),
        "preview": pages[0]["text"][:200] if pages else "",

    }
