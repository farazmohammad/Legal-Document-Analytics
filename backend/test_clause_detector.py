from services.pdf_parser import extract_text_from_pdf
from services.clause_detector import detect_clauses


PDF_PATH = "text_based_legal_agreement.pdf"


pages = extract_text_from_pdf(PDF_PATH)

clauses = detect_clauses(pages)

for clause in clauses:
    print("\n==============================")
    print("CLAUSE:", clause["clause_number"])
    print("TITLE:", clause["title"])
    print("PAGE:", clause["page_number"])
    print("TEXT:", clause["text"])