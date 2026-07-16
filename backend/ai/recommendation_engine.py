def recommend(risk_level):

    if risk_level == "Critical":
        return [
            "Block Transaction",
            "Freeze Account",
            "Force Multi-Factor Authentication (MFA)",
            "Notify Security Operations Center (SOC)"
        ]

    elif risk_level == "High":
        return [
            "Require OTP Verification",
            "Notify Security Team"
        ]

    elif risk_level == "Medium":
        return [
            "Monitor User Activity"
        ]

    else:
        return [
            "No Action Required"
        ]