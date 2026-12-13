
def apply_defense(risk_assessment):
    """
    Apply a simulated defensive action based on attack risk.
    No real package is installed, deleted or modified.
    Uses standard SupplyGuard risk classifications.
    """

    risk_level = risk_assessment.get("risk_level", "Unknown")

    if risk_level == "High":
        action = "Block"
        status = "Blocked"
        message = (
            "Package rejected because a high security risk "
            "was detected."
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
