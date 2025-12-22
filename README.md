# Agentic AI for Post-Discharge Care

A multi-agent, event-driven AI system that monitors patients for 14–20 days post-discharge,
computes recovery risk, escalates only when necessary, and keeps clinicians in the loop.

## Key Features
- Parallel agent execution (Patient, Risk, Escalation)
- Per-patient LangGraph lifecycle
- Knowledge Graph for recovery timelines
- On-prem / hybrid deployment ready
- Human-in-the-loop overrides

## Tech Stack
- FastAPI
- LangGraph
- Neo4j (Knowledge Graph)
- Qdrant (Vector Memory)
- MongoDB
- GPT-4.1 / Phi-3-Med / Llama 3.1

## Run
```bash
docker-compose -f infra/docker-compose.yml up -d
uvicorn backend.main:app --reload
