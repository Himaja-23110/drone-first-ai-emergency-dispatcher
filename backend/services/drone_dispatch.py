import math
from sqlalchemy.orm import Session
from backend.models.database import Drone, DroneStatus, Incident, IncidentStatus
from backend.services.mqtt_handler import publish_dispatch

def haversine(lat1, lon1, lat2, lon2):
    R = 6371.0
    phi1, phi2  = math.radians(lat1), math.radians(lat2)
    dphi        = math.radians(lat2 - lat1)
    dlambda     = math.radians(lon2 - lon1)
    a = math.sin(dphi/2)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2)**2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

def find_nearest_drone(db: Session, lat: float, lon: float):
    idle_drones = db.query(Drone).filter(Drone.status == DroneStatus.idle).all()
    if not idle_drones:
        return None
    return min(idle_drones, key=lambda d: haversine(lat, lon, d.latitude, d.longitude))

def dispatch_drone(db: Session, incident: Incident):
    drone = find_nearest_drone(db, incident.latitude, incident.longitude)
    if not drone:
        return {"success": False, "message": "No idle drones available"}

    drone.status               = DroneStatus.dispatched
    incident.status            = IncidentStatus.dispatched
    incident.assigned_drone_id = drone.id
    db.commit()

    distance    = haversine(incident.latitude, incident.longitude, drone.latitude, drone.longitude)
    eta_minutes = round((distance / 60) * 60, 1)

    publish_dispatch({
        "drone_id":    drone.id,
        "drone_name":  drone.name,
        "incident_id": incident.id,
        "target_lat":  incident.latitude,
        "target_lon":  incident.longitude,
        "eta_min":     eta_minutes,
    })

    return {
        "success":     True,
        "drone_id":    drone.id,
        "drone_name":  drone.name,
        "distance_km": round(distance, 2),
        "eta_minutes": eta_minutes,
        "message":     f"Drone {drone.name} dispatched — {distance:.2f} km away",
    }