def calculate_risk(data):

    risk = 0
    reasons = []

    # Foreign Login
    if data["location"] != "Coimbatore":
        risk += 25
        reasons.append("Foreign Login")

    # VPN
    if data["vpn"]:
        risk += 15
        reasons.append("VPN Detected")

    # Password Changed
    if data["password_changed"]:
        risk += 15
        reasons.append("Password Changed")

    # High Amount
    if data["amount"] > 100000:
        risk += 30
        reasons.append("High Transaction Amount")

    # New Beneficiary
    if data["new_beneficiary"]:
        risk += 15
        reasons.append("New Beneficiary")

    if risk >= 80:
        level = "Critical"

    elif risk >= 50:
        level = "High"

    elif risk >= 25:
        level = "Medium"

    else:
        level = "Low"

    return {

        "risk_score": risk,

        "risk_level": level,

        "reasons": reasons

    }