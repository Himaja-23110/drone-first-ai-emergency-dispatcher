from dotenv import load_dotenv
import os

load_dotenv()

APP_NAME = os.getenv("APP_NAME", "DroneFirstIgnite")
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", 8000))
DEBUG    = os.getenv("DEBUG", "True") == "True"

MQTT_BROKER         = os.getenv("MQTT_BROKER", "localhost")
MQTT_PORT           = int(os.getenv("MQTT_PORT", 1883))
MQTT_TOPIC_DISPATCH = os.getenv("MQTT_TOPIC_DISPATCH", "drone/dispatch")
MQTT_TOPIC_STATUS   = os.getenv("MQTT_TOPIC_STATUS", "drone/status")

AI_MODEL_PATH        = os.getenv("AI_MODEL_PATH", "ai_model/yolov8n.pt")
CONFIDENCE_THRESHOLD = float(os.getenv("CONFIDENCE_THRESHOLD", 0.5))

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dronefirst.db")