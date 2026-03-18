from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Enum as SAEnum
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime
import enum, sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from config.settings import DATABASE_URL

engine       = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base         = declarative_base()

class IncidentStatus(str, enum.Enum):
    detected   = "detected"
    dispatched = "dispatched"
    resolved   = "resolved"

class DroneStatus(str, enum.Enum):
    idle       = "idle"
    dispatched = "dispatched"
    returning  = "returning"
    charging   = "charging"

class Incident(Base):
    __tablename__ = "incidents"
    id                = Column(Integer, primary_key=True, index=True)
    type              = Column(String, default="accident")
    location_name     = Column(String, default="Unknown")
    latitude          = Column(Float)
    longitude         = Column(Float)
    severity          = Column(String, default="moderate")
    status            = Column(SAEnum(IncidentStatus), default=IncidentStatus.detected)
    detected_at       = Column(DateTime, default=datetime.utcnow)
    resolved_at       = Column(DateTime, nullable=True)
    assigned_drone_id = Column(Integer, nullable=True)
    confidence        = Column(Float, default=0.0)

class Drone(Base):
    __tablename__ = "drones"
    id        = Column(Integer, primary_key=True, index=True)
    name      = Column(String)
    latitude  = Column(Float)
    longitude = Column(Float)
    status    = Column(SAEnum(DroneStatus), default=DroneStatus.idle)
    battery   = Column(Float, default=100.0)
    payload   = Column(String, default="medical_kit")

def init_db():
    Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()