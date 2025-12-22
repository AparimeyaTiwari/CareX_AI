from memory.vector_store import PatientVectorStore
store = PatientVectorStore()

async def memory_agent(state: dict) -> dict:
    pid = state.get("patient_id")
    summary = state.get("patient_summary")
    day = state.get("day", 1)

    if not pid or not summary:
        return {}
    point_id = store.embed_and_store(pid, summary, {"day": day, "type": "checkin"})
    return {"memory_written": bool(point_id)}
