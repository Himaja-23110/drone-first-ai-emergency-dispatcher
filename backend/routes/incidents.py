from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from datetime import datetime
from backend.models.database import get_db, Incident, IncidentStatus
from backend.services.drone_dispatch import dispatch_drone
import cv2

router = APIRouter(prefix="/incidents", tags=["Incidents"])

latest_detection = {"detected": False, "label": "", "confidence": 0}

def generate_frames():
    cap = cv2.VideoCapture(0)
    while True:
        success, frame = cap.read()
        if not success:
            break
        try:
            from backend.services.accident_detection import detect_from_frame
            detections = detect_from_frame(frame)
            if detections:
                best = max(detections, key=lambda d: d["confidence"])
                latest_detection.update({"detected": True, "label": best["label"], "confidence": best["confidence"]})
                x1, y1, x2, y2 = best["bbox"]
                cv2.rectangle(frame, (x1,y1), (x2,y2), (0,0,255), 2)
                cv2.putText(frame, f"{best['label']} {best['confidence']:.0%}",
                           (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,255), 2)
            else:
                latest_detection["detected"] = False
        except:
            pass
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@router.get("/camera/live")
def live_camera():
    return StreamingResponse(
        generate_frames(),
        media_type="multipart/x-mixed-replace;boundary=frame"
    )

@router.get("/camera/status")
def camera_status():
    return latest_detection

@router.get("/")
def list_incidents(db: Session = Depends(get_db)):
    return db.query(Incident).order_by(Incident.detected_at.desc()).all()

@router.post("/manual")
def manual_incident(
    lat: float,
    lon: float,
    location_name: str = "Manual Alert",
    severity: str = "severe",
    db: Session = Depends(get_db)
):
    incident = Incident(
        type="manual",
        location_name=location_name,
        latitude=lat,
        longitude=lon,
        severity=severity,
        confidence=1.0
    )
    db.add(incident)
    db.commit()
    db.refresh(incident)
    return {"incident_id": incident.id, "dispatch": dispatch_drone(db, incident)}

@router.post("/seed")
def seed_incidents(db: Session = Depends(get_db)):
    if db.query(Incident).count() > 0:
        return {"message": "Already seeded"}
    samples = [
        Incident(type="vehicle_collision", location_name="MG Road Junction",     latitude=17.3850, longitude=78.4867, severity="severe",   confidence=0.92, status=IncidentStatus.dispatched, assigned_drone_id=1),
        Incident(type="pedestrian_hit",    location_name="Ring Road Flyover",    latitude=17.4100, longitude=78.5100, severity="critical", confidence=0.88, status=IncidentStatus.dispatched, assigned_drone_id=2),
        Incident(type="vehicle_collision", location_name="Hitech City Junction", latitude=17.4489, longitude=78.3765, severity="moderate", confidence=0.79, status=IncidentStatus.detected),
    ]
    db.add_all(samples)
    db.commit()
    return {"message": f"{len(samples)} incidents seeded"}

@router.put("/{incident_id}/resolve")
def resolve_incident(incident_id: int, db: Session = Depends(get_db)):
    inc = db.query(Incident).filter(Incident.id == incident_id).first()
    if not inc:
        raise HTTPException(404, "Not found")
    inc.status      = IncidentStatus.resolved
    inc.resolved_at = datetime.utcnow()
    db.commit()
    return {"status": "resolved"}