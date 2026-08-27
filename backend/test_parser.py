from services.pdf_parser import extract_text_from_pdf


pdf_path = "text_based_legal_agreement.pdf"

pages = extract_text_from_pdf(pdf_path)

for page in pages:
    print("\n-------------------------")
    print("PAGE:", page["page_number"])
    print("-------------------------")
    print(page["text"])