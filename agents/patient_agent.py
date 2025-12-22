# creates summary for memory + conversational reply
async def patient_agent(state: dict) -> dict:
    pid = state.get("patient_id")
    checkin = state.get("checkin_data", {}) or {}
    day = state.get("day", 1)

    summary = f"Day {day} - pain={checkin.get('pain')} meds_taken={checkin.get('meds_taken')}"
    return {"patient_summary": summary}
