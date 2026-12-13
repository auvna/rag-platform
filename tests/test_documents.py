from io import BytesIO

from fastapi.testclient import TestClient
from pypdf import PdfWriter

from app.main import app

client = TestClient(app)

def make_blank_pdf(pages: int) -> bytes:
    writer = PdfWriter()
    for _ in range(pages):
        writer.add_blank_page(width= 72, height= 72)
    buffer = BytesIO()
    writer.write(buffer)
    return buffer.getvalue()

def test_upload_rejects_non_pdf():
    response = client.post(
        "/documents", files={"file": ("notes.txt", b"hello", "text/plain")}
    )
    assert response.status_code == 400

def test_upload_rejects_corrupt_pdf():
    response = client.post(
        "/documents", files={"file": ("broken.pdf", b"not a pdf", "application/pdf")}
    )
    assert response.status_code == 400

def test_upload_counts_pages():
    pdf = make_blank_pdf(3)
    response = client.post(
        "/documents", files={"file": ("blank.pdf", pdf, "application/pdf")}
    )
    assert response.status_code == 200
    assert response.json()["pages"] == 3
    assert response.json()["filename"] == "blank.pdf"

