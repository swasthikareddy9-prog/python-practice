def predict_risk(analysis, correlation):

    risk_report = []

    for user in analysis["all_users"]:

        failed_attempts = analysis["failed_users"].get(user, 0)

        score = 0
        reasons = []
        recommendations = []

        # -----------------------------
        # Rule 1: Failed Login Attempts
        # -----------------------------

        if failed_attempts >= 5:
            score += 40
            reasons.append("Repeated failed logins")

        elif failed_attempts >= 2:
            score += 20
            reasons.append("Multiple failed logins")

        elif failed_attempts == 1:
            score += 5
            reasons.append("Single failed login before successful authentication")

        # -----------------------------
        # Rule 2: Correlation Findings
        # -----------------------------

        for finding in correlation:

            if user in finding:

                if "Possible brute-force attack" in finding:
                    score += 30
                    reasons.append("Brute-force pattern detected")

                if "Suspicious login activity" in finding:
                    score += 15
                    reasons.append("Suspicious login activity")

                if "Unusual login time" in finding:
                    score += 15
                    reasons.append("Unusual login time")

                if "Multiple users detected" in finding:
                    score += 10
                    reasons.append("Shared IP with another user")

        # -----------------------------
        # Decide Risk Level
        # -----------------------------

        if score >= 60:
            risk = "HIGH"

        elif score >= 30:
            risk = "MEDIUM"

        else:
            risk = "LOW"

        if len(reasons) == 0:
            reasons.append("No suspicious activity detected")

        # -----------------------------
        # AI Recommendations
        # -----------------------------

        if risk == "HIGH":
            recommendations = [
                "Immediately reset the user's password.",
                "Temporarily lock the account.",
                "Enable Multi-Factor Authentication (MFA).",
                "Investigate suspicious IP addresses."
            ]

        elif risk == "MEDIUM":
            recommendations = [
                "Monitor future login attempts.",
                "Enable Multi-Factor Authentication (MFA).",
                "Notify the user about suspicious activity."
            ]

        else:
            recommendations = [
                "No immediate action required.",
                "Continue regular monitoring."
            ]

        risk_report.append({
    "user": user,
    "failed_attempts": failed_attempts,
    "score": score,
    "risk": risk,
    "reasons": reasons,
    "recommendations": recommendations
})

    return risk_report