from fastapi import FastAPI
from fastapi.responses import FileResponse
from contextlib import asynccontextmanager
import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from config.settings import APP_HOST, APP_PORT, APP_NAME
from backend.models.database import init_db
from backend.services.mqtt_handler import start_mqtt
from backend.routes.incidents import router as incidents_router
from backend.routes.drones    import router as drones_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    start_mqtt()
    yield

app = FastAPI(title=APP_NAME, version="1.0.0", lifespan=lifespan)

app.include_router(incidents_router)
app.include_router(drones_router)

@app.get("/")
def dashboard():
    base = os.path.dirname(os.path.abspath(__file__))
    return FileResponse(os.path.join(base, "frontend", "templates", "dashboard.html"))

@app.get("/health")
def health():
    return {"status": "ok", "app": APP_NAME}

@app.get("/stats")
def stats():
    from backend.models.database import SessionLocal, Incident, Drone, IncidentStatus, DroneStatus
    db = SessionLocal()
    try:
        return {
            "active_incidents": db.query(Incident).filter(Incident.status != IncidentStatus.resolved).count(),
            "severe_incidents": db.query(Incident).filter(Incident.severity.in_(["severe","critical"]), Incident.status != IncidentStatus.resolved).count(),
            "drones_available": db.query(Drone).filter(Drone.status == DroneStatus.idle).count(),
            "total_drones":     db.query(Drone).count(),
            "resolved_today":   db.query(Incident).filter(Incident.status == IncidentStatus.resolved).count(),
            "cameras_online":   5,
            "cameras_total":    6,
            "ambulances_ready": 2,
            "avg_response_min": 2.4,
        }
    finally:
        db.close()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host=APP_HOST, port=APP_PORT, reload=True)