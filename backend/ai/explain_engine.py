def explain(data):

    reasons = []

    if data["location"] != "Coimbatore":
        reasons.append("Foreign Login")

    if data["vpn"]:
        reasons.append("VPN Enabled")

    if data["password_changed"]:
        reasons.append("Password Changed")

    if data["new_beneficiary"]:
        reasons.append("New Beneficiary Added")

    if data["amount"] > 100000:
        reasons.append("High Value Transaction")

    return reasons