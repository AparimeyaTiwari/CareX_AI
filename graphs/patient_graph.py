from langgraph.graph import StateGraph, END
from graphs.state import PatientState
from backend.agents.patient_agent import patient_agent
from backend.agents.risk_agent import risk_agent
from backend.agents.memory_agent import memory_agent
from backend.agents.escalation_agent import escalation_agent

def build_patient_graph():
    graph = StateGraph(PatientState)

    graph.add_node("patient", patient_agent)
    graph.add_node("risk", risk_agent)
    graph.add_node("memory", memory_agent)
    graph.add_node("escalation", escalation_agent)

    graph.set_entry_point("patient")

    graph.add_edge("patient", "risk")
    graph.add_edge("patient", "memory")
    graph.add_edge("patient", "escalation")
    graph.add_edge("risk", "escalation")
    graph.add_edge("escalation", END)

    return graph.compile()
