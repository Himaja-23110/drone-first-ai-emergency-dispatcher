import numpy as np
import cv2, sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from config.settings import AI_MODEL_PATH, CONFIDENCE_THRESHOLD

model = None

def load_model():
    global model
    from ultralytics import YOLO
    model = YOLO(AI_MODEL_PATH)
    print(f"[AI] YOLOv8 loaded from {AI_MODEL_PATH}")

def detect_from_bytes(image_bytes: bytes):
    if model is None:
        load_model()
    nparr = np.frombuffer(image_bytes, np.uint8)
    frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    if frame is None:
        raise ValueError("Could not decode image")
    results    = model(frame)[0]
    detections = []
    for box in results.boxes:
        conf = float(box.conf[0])
        if conf >= CONFIDENCE_THRESHOLD:
            cls_id = int(box.cls[0])
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            detections.append({
                "label":      model.names[cls_id],
                "confidence": round(conf, 3),
                "bbox":       [x1, y1, x2, y2],
            })
    return detections