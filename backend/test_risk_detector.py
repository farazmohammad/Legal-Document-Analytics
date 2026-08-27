from services.pdf_parser import extract_text_from_pdf
from services.clause_detector import detect_clauses
from services.risk_detector import detect_risk


PDF_PATH = "text_based_legal_agreement.pdf"


pages = extract_text_from_pdf(PDF_PATH)

clauses = detect_clauses(pages)


for clause in clauses:

    result = detect_risk(clause)

    print("\n==============================")
    print("CLAUSE:", result["clause_number"])
    print("TITLE:", result["title"])
    print("PAGE:", result["page_number"])
    print("TEXT:", result["text"])

    print("\nRISKS:")

    for risk in result["risks"]:
        print("CATEGORY:", risk["category"])
        print("LEVEL:", risk["level"])
        print("REASON:", risk["reason"])