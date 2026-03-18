import paho.mqtt.client as mqtt
import json, sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from config.settings import MQTT_BROKER, MQTT_PORT, MQTT_TOPIC_DISPATCH, MQTT_TOPIC_STATUS

client = mqtt.Client(client_id="dronefirst-server")

def on_connect(c, userdata, flags, rc):
    print(f"[MQTT] Connected: code {rc}")
    c.subscribe(MQTT_TOPIC_STATUS)

def on_message(c, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        print(f"[MQTT] Drone status: {data}")
    except Exception as e:
        print(f"[MQTT] Parse error: {e}")

client.on_connect = on_connect
client.on_message = on_message

def start_mqtt():
    try:
        client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
        client.loop_start()
        print(f"[MQTT] Connected at {MQTT_BROKER}:{MQTT_PORT}")
    except Exception as e:
        print(f"[MQTT] WARNING: Could not connect ({e}). Continuing without MQTT.")

def publish_dispatch(payload: dict):
    try:
        client.publish(MQTT_TOPIC_DISPATCH, json.dumps(payload))
        print(f"[MQTT] Dispatched: {payload}")
    except Exception as e:
        print(f"[MQTT] Publish error: {e}")