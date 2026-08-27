import re


def detect_clauses(pages):
    """
    Detect numbered clauses from the pages returned by pdf_parser.py.
    """

    clauses = []

    heading_pattern = re.compile(
        r"^\s*(\d+)\.\s+(.+?)\s*$"
    )

    current_clause = None

    for page in pages:

        # Your pdf_parser returns dictionaries
        page_number = page["page_number"]
        page_text = page["text"]

        lines = page_text.splitlines()

        for line in lines:

            line = line.strip()

            if not line:
                continue

            match = heading_pattern.match(line)

            if match:

                # Save previous clause
                if current_clause:
                    current_clause["text"] = current_clause["text"].strip()
                    clauses.append(current_clause)

                clause_number = match.group(1)
                title = match.group(2).strip()

                current_clause = {
                    "clause_number": clause_number,
                    "title": title,
                    "page": page_number,
                    "text": ""
                }

            elif current_clause:

                current_clause["text"] += " " + line

    # Save final clause
    if current_clause:
        current_clause["text"] = current_clause["text"].strip()
        clauses.append(current_clause)

    return clauses