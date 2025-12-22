from fastapi import APIRouter, HTTPException
from graphs.patient_graph import build_patient_graph

router = APIRouter()

@router.post("/checkin")
async def checkin(payload: dict):
    # expected payload: {"patient_id":"p1", "day":1, "checkin_data": {...}}
    try:
        graph = build_patient_graph()
        result = await graph.ainvoke(payload)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
