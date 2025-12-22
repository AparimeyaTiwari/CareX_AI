import json

LEARNING_FILE = "learning/overrides.jsonl"

def record_override(data: dict):
    with open(LEARNING_FILE, "a") as f:
        f.write(json.dumps(data) + "\n")
