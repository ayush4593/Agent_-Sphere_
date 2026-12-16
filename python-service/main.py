from fastapi import FastAPI, UploadFile, File, HTTPException
from pydantic import BaseModel
from pypdf import PdfReader
from docx import Document
from io import BytesIO
from pathlib import Path

app = FastAPI(title="AgentSphere Document Service", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok", "service": "document-processing"}

@app.post("/process")
async def process_document(file: UploadFile = File(...)):
    name = file.filename or "upload"
    ext = Path(name).suffix.lower()
    data = await file.read()
    if len(data) > 8 * 1024 * 1024:
        raise HTTPException(413, "File exceeds 8 MB limit")
    try:
        if ext in {".txt", ".md"}:
            text = data.decode("utf-8", errors="replace")
        elif ext == ".pdf":
            reader = PdfReader(BytesIO(data))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        elif ext == ".docx":
            doc = Document(BytesIO(data))
            text = "\n".join(p.text for p in doc.paragraphs)
        else:
            raise HTTPException(415, "Supported formats: TXT, MD, PDF, DOCX")
        text = text[:200000]
        chunks = [text[i:i+1200] for i in range(0, len(text), 1000) if text[i:i+1200].strip()]
        return {"filename": name, "characters": len(text), "text": text, "chunks": chunks, "chunk_count": len(chunks), "status": "processed"}
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(400, "Could not extract document text") from exc
