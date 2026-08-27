def calculate_risk_score(risks):
    """
    Calculate an overall risk score from detected risks.
    """

    score_map = {
        "High": 80,
        "Medium": 50,
        "Low": 20
    }

    if not risks:
        return 0

    scores = []

    for risk in risks:
        level = risk.get("level", "Low")
        scores.append(score_map.get(level, 20))

    return max(scores)


def get_risk_level(score):
    """
    Convert a numerical score into a risk level.
    """

    if score >= 70:
        return "High"

    if score >= 40:
        return "Medium"

    return "Low"