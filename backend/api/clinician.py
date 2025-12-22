# backend/api/clinician.py
from fastapi import APIRouter
from typing import Dict

router = APIRouter(prefix="/clinician", tags=["clinician"])
# in-memory overrides store for hackathon (persist later to Mongo)
OVERRIDES: Dict[str, dict] = {}

@router.post("/override")
async def clinician_override(payload: dict):
    """
    payload: {"patient_id": "patient_123", "override": {"escalate": false}}
    """
    pid = payload.get("patient_id")
    if not pid:
        return {"error": "patient_id required"}
    OVERRIDES[pid] = payload.get("override", {})
    return {"status": "ok", "patient_id": pid}
