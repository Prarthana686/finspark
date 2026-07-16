def classify_attack(data):

    if (
        data["vpn"]
        and data["amount"] > 100000
        and data["new_beneficiary"]
    ):
        return "Account Takeover"

    elif data["failed_logins"] >= 5:
        return "Brute Force Attack"

    elif data["password_changed"]:
        return "Credential Theft"

    else:
        return "Normal Activity"