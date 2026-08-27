from services.risk_scoring import calculate_risk_score, get_risk_level


test_cases = [
    {
        "name": "High risk",
        "risks": [
            {"level": "High"},
            {"level": "High"}
        ]
    },
    {
        "name": "Medium risk",
        "risks": [
            {"level": "Medium"}
        ]
    },
    {
        "name": "Low risk",
        "risks": [
            {"level": "Low"}
        ]
    }
]


for test_case in test_cases:

    score = calculate_risk_score(test_case["risks"])
    level = get_risk_level(score)

    print("\n==============================")
    print("TEST:", test_case["name"])
    print("SCORE:", score)
    print("LEVEL:", level)