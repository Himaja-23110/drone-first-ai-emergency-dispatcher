import paho.mqtt.client as mqtt
import json, time, random, requests

BROKER   = "localhost"
PORT     = 1883
TOPIC    = "drone/status"
API_BASE = "http://localhost:8000"

DRONES = [
    {"id": 1, "name": "DRN-001 Eagle",  "lat": 17.3850, "lon": 78.4867, "status": "idle",      "battery": 95.0},
    {"id": 2, "name": "DRN-002 Falcon", "lat": 17.4400, "lon": 78.3489, "status": "dispatched", "battery": 82.0},
    {"id": 3, "name": "DRN-003 Hawk",   "lat": 17.3616, "lon": 78.4747, "status": "charging",   "battery": 34.0},
    {"id": 4, "name": "DRN-004 Swift",  "lat": 17.4100, "lon": 78.5100, "status": "idle",       "battery": 88.0},
]

client = mqtt.Client(client_id="drone-simulator")
try:
    client.connect(BROKER, PORT)
    client.loop_start()
    print(f"[SIM] MQTT connected")
except Exception as e:
    print(f"[SIM] MQTT not available ({e}). Using HTTP only.")

print("[SIM] Simulator started. Sending GPS every 2s...")

try:
    while True:
        for d in DRONES:
            d["lat"]     += random.uniform(-0.0008, 0.0008)
            d["lon"]     += random.uniform(-0.0008, 0.0008)
            d["battery"]  = max(0, d["battery"] - random.uniform(0, 0.05))

            payload = {
                "drone_id":  d["id"],
                "name":      d["name"],
                "latitude":  round(d["lat"], 6),
                "longitude": round(d["lon"], 6),
                "status":    d["status"],
                "battery":   round(d["battery"], 1),
            }

            try:
                client.publish(TOPIC, json.dumps(payload))
            except:
                pass

            try:
                requests.put(
                    f"{API_BASE}/drones/{d['id']}/location",
                    params={"lat": payload["latitude"], "lon": payload["longitude"], "battery": payload["battery"]},
                    timeout=1,
                )
            except:
                pass

            print(f"[SIM] {d['name']} → lat={payload['latitude']} lon={payload['longitude']} bat={payload['battery']}%")

        time.sleep(2)

except KeyboardInterrupt:
    print("[SIM] Stopped.")
    client.loop_stop()