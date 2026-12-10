
def apply_defense(risk_assessment):
    """
    Apply a simulated defensive action based on attack risk.
    No real package is installed, deleted or modified.
    """

    risk_level = risk_assessment.get("risk_level", "Unknown")

    if risk_level == "Critical":
        action = "Block"
        status = "Blocked"
        message = (
            "Package rejected because a critical security threat "
            "was detected."
        )

    elif risk_level == "High":
        action = "Quarantine"
        status = "Quarantined"
        message = (
            "Package isolated for manual security review."
        )

    elif risk_level == "Medium":
        action = "Manual Review"
        status = "Pending Approval"
        message = (
            "Package requires approval before it can be accepted."
        )

    elif risk_level in ("Low", "Safe"):
        action = "Allow"
        status = "Allowed"
        message = (
            "No blocking security action is required."
        )

    else:
        action = "Manual Review"
        status = "Pending Approval"
        message = (
            "Risk level is unknown. Manual security review is required."
        )

    return {
        "defense_action": action,
        "defense_status": status,
        "message": message
    }
