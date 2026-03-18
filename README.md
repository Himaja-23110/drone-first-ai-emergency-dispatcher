# 🚁 Drone First — AI Powered Emergency Dispatcher

An intelligent emergency response system that uses AI to detect road accidents in real-time and automatically dispatches the nearest drone for first aid delivery.

---

## 🌟 Features

- 🔍 **Real-time Accident Detection** — YOLOv8 model detects accidents via CCTV/webcam
- 🚁 **Auto Drone Dispatch** — Nearest idle drone dispatched using Haversine formula
- 📍 **Live GPS Tracking** — Real-time drone location on Leaflet map
- 📡 **MQTT Communication** — Drone-to-server messaging via MQTT protocol
- 🏥 **Hospital Dashboard** — Real-time emergency alerts to hospitals
- 🗺️ **Route Optimization** — A* algorithm for optimal drone path
- 📊 **Live Dashboard** — 5-page web app with real-time stats

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI, Python |
| AI Model | YOLOv8 (Ultralytics) |
| Computer Vision | OpenCV |
| Database | SQLite + SQLAlchemy |
| Messaging | MQTT (Paho) |
| Frontend | HTML, CSS, JavaScript |
| Map | Leaflet.js + OpenStreetMap |
| Algorithm | Haversine, A* Search |

---

## 📁 Project Structure
```
DroneFirstAI/
├── app.py
├── requirements.txt
├── config/settings.py
├── backend/
│   ├── models/database.py
│   ├── routes/drones.py
│   ├── routes/incidents.py
│   └── services/
│       ├── accident_detection.py
│       ├── drone_dispatch.py
│       └── mqtt_handler.py
├── frontend/templates/dashboard.html
└── simulation/drone_sim.py
```

---

## 🚀 Setup & Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run server
```bash
python app.py
```

### 3. Seed demo data
```bash
curl -X POST http://localhost:8000/drones/seed
curl -X POST http://localhost:8000/incidents/seed
```

### 4. Open dashboard
```
http://localhost:8000
```

---

## 📡 API Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| GET | `/` | Dashboard UI |
| GET | `/health` | Health check |
| GET | `/stats` | Live statistics |
| GET | `/drones/` | List all drones |
| POST | `/drones/seed` | Add demo drones |
| GET | `/incidents/` | List incidents |
| POST | `/incidents/manual` | Manual incident |
| GET | `/incidents/camera/live` | Live webcam feed |
| GET | `/docs` | Swagger API docs |

---

## 🧮 Algorithms

### Haversine Formula
Calculates great-circle distance to find nearest drone for dispatch.

### A* Route Optimization
Finds optimal flight path — 40% faster than Dijkstra on urban grids.

---



