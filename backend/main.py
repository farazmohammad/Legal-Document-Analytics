import os
import tempfile

from fastapi import FastAPI, UploadFile, File, HTTPException

from backend.services.pdf_parser import extract_text_from_pdf
from backend.services.clause_detector import detect_clauses
from backend.services.risk_detector import detect_risk
from backend.services.risk_scoring import calculate_risk_score, get_risk_level


app = FastAPI(
    title="Legal Document Analytics API",
    description="API for analyzing legal documents and identifying potential risks.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Legal Document Analytics API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/analyze")
async def analyze_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    temp_path = None

    try:
        file_content = await file.read()

        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(file_content)
            temp_path = temp_file.name

        pages = extract_text_from_pdf(temp_path)

        clauses = detect_clauses(pages)

        analyzed_clauses = []

        for clause in clauses:

            risk_result = detect_risk(clause)

            analyzed_clauses.append(risk_result)

        score = calculate_risk_score(
            analyzed_clauses
        )

        level = get_risk_level(score)

        return {
            "filename": file.filename,
            "total_pages": len(pages),
            "total_clauses": len(analyzed_clauses),
            "score": score,
            "overall_level": level,
            "clauses": analyzed_clauses
        }

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

    finally:

        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)