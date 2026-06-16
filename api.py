from fastapi import FastAPI
from pydantic import BaseModel
from extractor import extract, ClinicalExtract   # reuse your existing core
from db import save_extraction, recent   # add this import


app = FastAPI(title="Clinical Text Extractor API")

class ExtractRequest(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/extract", response_model=ClinicalExtract)
def extract_endpoint(req: ExtractRequest):
    result = extract(req.text)
    save_extraction(req.text, result.model_dump())
    return result

@app.get("/history")
def history():
    return recent()