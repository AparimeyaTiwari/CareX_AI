from typing import TypedDict
from langgraph.channels import LastValue, AnyValue

class PatientState(TypedDict, total=False):
    patient_id: str
    day: int
    checkin_data: LastValue[dict]
    patient_summary: LastValue[str]
    risk_report: AnyValue[dict]
    escalation_decision: AnyValue[dict]
    memory_written: AnyValue[bool]
