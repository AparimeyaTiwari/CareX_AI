async def human_loop_agent(state: dict) -> dict:
    decision = state["escalation_decision"]

    if decision["escalate"]:
        decision["requires_clinician_review"] = True
    else:
        decision["requires_clinician_review"] = False

    return {"escalation_decision": decision}
