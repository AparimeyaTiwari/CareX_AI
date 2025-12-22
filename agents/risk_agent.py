from backend.config.settings import settings
from memory.knowledge_graph import KnowledgeGraph

kg = KnowledgeGraph()

async def risk_agent(state: dict) -> dict:
    checkin = state.get("checkin_data", {}) or {}
    pid = state.get("patient_id")
    day = state.get("day", 1)
    pain = int(checkin.get("pain", 0) or 0)
    meds = bool(checkin.get("meds_taken", True))

    base = 20
    if not meds: base += 40
    if pain > 7: base += 30
    risk_score = min(100, base)

    # update KG (safe no-ops if disabled)
    kg.add_daily_status(pid, day, pain)

    return {"risk_report": {"risk_score": risk_score, "reason": "symptoms/adherence"}}
