import asyncio

class EventDispatcher:
    async def dispatch(self, patient_id: str, payload: dict):
        await asyncio.gather(
            self.run_patient_agent(patient_id, payload),
            self.run_risk_agent(patient_id, payload)
        )

    async def run_patient_agent(self, patient_id, payload):
        print(f"[PatientAgent] {patient_id}")

    async def run_risk_agent(self, patient_id, payload):
        print(f"[RiskAgent] {patient_id}")
