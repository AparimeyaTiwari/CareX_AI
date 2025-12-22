async def escalation_agent(state: dict) -> dict:
    risk = state.get("risk_report")
    if not risk:
        return {}
    score = int(risk.get("risk_score", 0))
    if score >= 80:
        decision = {"escalate": True, "message": "High risk - notify clinician"}
    elif score >= 50:
        decision = {"escalate": False, "message": "Monitor closely"}
    else:
        decision = {"escalate": False, "message": "Low risk"}

    # send notifications here based on decision (non-blocking)
    return {"escalation_decision": decision}
