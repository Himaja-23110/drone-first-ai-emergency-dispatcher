from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.models.database import get_db, Drone, DroneStatus

router = APIRouter(prefix="/drones", tags=["Drones"])

@router.get("/")
def list_drones(db: Session = Depends(get_db)):
    return db.query(Drone).all()

@router.post("/seed")
def seed_drones(db: Session = Depends(get_db)):
    if db.query(Drone).count() > 0:
        return {"message": "Already seeded", "count": db.query(Drone).count()}
    drones = [
        Drone(name="DRN-001 Eagle",  latitude=17.3850, longitude=78.4867, payload="medical_kit",      battery=95.0),
        Drone(name="DRN-002 Falcon", latitude=17.4400, longitude=78.3489, payload="camera",           battery=82.0),
        Drone(name="DRN-003 Hawk",   latitude=17.3616, longitude=78.4747, payload="fire_suppression", battery=34.0, status=DroneStatus.charging),
        Drone(name="DRN-004 Swift",  latitude=17.4100, longitude=78.5100, payload="medical_kit",      battery=88.0),
    ]
    db.add_all(drones)
    db.commit()
    return {"message": f"{len(drones)} drones seeded"}

@router.put("/{drone_id}/status")
def update_status(drone_id: int, status: DroneStatus, db: Session = Depends(get_db)):
    drone = db.query(Drone).filter(Drone.id == drone_id).first()
    if not drone:
        raise HTTPException(404, "Drone not found")
    drone.status = status
    db.commit()
    return {"drone_id": drone_id, "status": status}

@router.put("/{drone_id}/location")
def update_location(drone_id: int, lat: float, lon: float, battery: float = None, db: Session = Depends(get_db)):
    drone = db.query(Drone).filter(Drone.id == drone_id).first()
    if not drone:
        raise HTTPException(404, "Drone not found")
    drone.latitude  = lat
    drone.longitude = lon
    if battery is not None:
        drone.battery = battery
    db.commit()
    return {"ok": True}