def calculate_abuse_risk(data):

    score = 0

    if data["abuse_score"] >= 90:
        score += 10

    elif data["abuse_score"] >= 70:
        score += 7

    elif data["abuse_score"] >= 50:
        score += 5

    if data["reports"] >= 100:
        score += 3

    if data["is_tor"]:
        score += 5

    if score >= 15:
        level = "CRITICAL"

    elif score >= 10:
        level = "HIGH"

    elif score >= 5:
        level = "MEDIUM"

    else:
        level = "LOW"

    return score, level
