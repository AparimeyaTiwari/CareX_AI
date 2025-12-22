import asyncio
from graphs.patient_graph import build_patient_graph

async def run():
    graph = build_patient_graph()

    result = await graph.ainvoke({
        "patient_id": "patient_123",
        "checkin_data": {
            "pain": 8,
            "meds_taken": False
        }
    })

    print(result)

asyncio.run(run())
