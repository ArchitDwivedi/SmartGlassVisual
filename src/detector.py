from ultralytics import YOLO

class ObjectDetector:
    def __init__(self, mode="indoor"):
        if mode == "indoor":
            self.model = YOLO("yolo11n.pt")  # for laptop simulation
        elif mode == "outdoor":
            self.model = YOLO("yolo11n.pt")
        else:
            self.model = YOLO("yolo11n.pt")

    def detect_objects(self, frame):
        results = self.model(frame, conf=0.5, verbose=False)
        detections = []
        for r in results:
            for box in r.boxes:
                detections.append({
                    "name": self.model.names[int(box.cls)],
                    "bbox": tuple(map(int, box.xyxy[0])),
                })
        return detections
