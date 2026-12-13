from io import BytesIO

from pypdf import PdfReader

def extract_pages(data: bytes) -> list[dict]:
    reader = PdfReader(BytesIO(data))
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        pages.append({"page": number, "text": text})
    return pages
