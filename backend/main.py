from fastapi import FastAPI
from backend.config.settings import settings
from backend.api import patient, clinician

app = FastAPI(title=settings.APP_NAME)

app.include_router(patient.router, prefix="/patient")
app.include_router(clinician.router, prefix="/clinician")

@app.get("/health")
async def health():
    return {"status": "ok"}
