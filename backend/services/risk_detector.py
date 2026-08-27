import re


def detect_risk(clause):
    """
    Analyze a clause and assign a basic risk level
    based on predefined legal-risk patterns.
    """

    text = clause["text"].lower()

    risks = []

    # Financial penalties
    if re.search(r"late fee|penalty|fine|charge", text):
        risks.append({
            "category": "Financial",
            "level": "Medium",
            "reason": "The clause contains a financial penalty or additional charge."
        })

    # Termination
    if re.search(r"terminate|termination|end this agreement", text):
        risks.append({
            "category": "Termination",
            "level": "Medium",
            "reason": "The agreement contains conditions related to termination."
        })

    # Liability / damages
    if re.search(r"liable|liability|damage|damages|loss", text):
        risks.append({
            "category": "Liability",
            "level": "High",
            "reason": "The clause may place responsibility for damages or losses on a party."
        })

    # Tenant responsibilities
    if re.search(r"responsible for|shall be responsible|maintenance", text):
        risks.append({
            "category": "Responsibility",
            "level": "Medium",
            "reason": "The clause assigns specific responsibilities to a party."
        })

    # Governing law
    if re.search(r"governed by|laws of india|jurisdiction", text):
        risks.append({
            "category": "Legal",
            "level": "Low",
            "reason": "The clause specifies the governing law or jurisdiction."
        })

    # No risk pattern found
    if not risks:
        risks.append({
            "category": "General",
            "level": "Low",
            "reason": "No predefined high-risk pattern was detected."
        })

    return {
        "clause_number": clause["clause_number"],
        "title": clause["title"],
        "page_number": clause["page_number"],
        "text": clause["text"],
        "risks": risks
    }