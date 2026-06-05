import json

def get_risk_level(score):

    if score <= 5:
        return "LOW"

    elif score <= 10:
        return "MEDIUM"

    elif score <= 15:
        return "HIGH"

    return "CRITICAL"


def calculate_risks():

    with open("data/risk_register.json") as f:
        risks = json.load(f)

    for risk in risks:

        inherent = risk["likelihood"] * risk["impact"]

        residual = max(
            inherent - risk["control_effectiveness"],
            0
        )

        risk["inherent_risk"] = inherent
        risk["residual_risk"] = residual

        risk["risk_level"] = get_risk_level(residual)

    return risks
