
from pathlib import Path
from datetime import datetime, timezone

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field, field_validator

from .triage import analyze


# =========================
# PROJECT PATHS
# =========================

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"
INDEX_FILE = FRONTEND_DIR / "index.html"

if not INDEX_FILE.exists():
    raise FileNotFoundError(
        f"Frontend index.html not found: {INDEX_FILE}"
    )


# =========================
# APPLICATION
# =========================

app = FastAPI(
    title="Multilingual Medical Triage Classifier",
    version="0.2.0",
    description="Educational prototype only; not for clinical use."
)


# =========================
# DEMO ALERT QUEUE
# =========================

alerts = []
MAX_ALERTS = 100


# =========================
# REQUEST VALIDATION
# =========================

class TriageRequest(BaseModel):
    symptoms: str = Field(min_length=1, max_length=2000)
    age: int | None = Field(default=None, ge=0, le=120)

    @field_validator("symptoms")
    @classmethod
    def validate_symptoms(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("Symptoms cannot contain only spaces.")

        return value


# =========================
# FRONTEND
# =========================

@app.get("/")
def home():
    return FileResponse(INDEX_FILE)


app.mount(
    "/frontend",
    StaticFiles(directory=str(FRONTEND_DIR)),
    name="frontend"
)


# =========================
# TRIAGE ENDPOINT
# =========================

@app.post("/triage")
def triage(payload: TriageRequest):

    result = analyze(
        payload.symptoms,
        payload.age
    )

    if result.get("staff_alert"):

        alert = {
            "created_at": datetime.now(timezone.utc).isoformat(),
            "priority": result["priority"],
            "status": "DEMO_QUEUE"
        }

        alerts.insert(0, alert)

        if len(alerts) > MAX_ALERTS:
            alerts.pop()

    result["alert_queue_size"] = len(alerts)

    return result


# =========================
# ALERTS ENDPOINT
# =========================

@app.get("/alerts")
def get_alerts():

    return {
        "mode": "SIMULATED_QUEUE_NOTIFICATIONS",
        "total": len(alerts),
        "alerts": alerts
    }


# =========================
# CLEAR DEMO QUEUE
# =========================

@app.delete("/alerts")
def clear_alerts():

    alerts.clear()

    return {
        "status": "cleared",
        "total": 0
    }


# =========================
# HEALTH CHECK
# =========================

@app.get("/health")
def health():

    return {
        "status": "ok",
        "prototype": True
    }
