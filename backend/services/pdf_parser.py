import pymupdf


def extract_text_from_pdf(file_path):
    """
    Extract text from a PDF while preserving page numbers.
    """

    pages = []

    with pymupdf.open(file_path) as document:

        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": text
            })

    return pages