FOCAL_LENGTH = 650  # laptop webcam approx

REAL_HEIGHT = {
    "person": 170,
    "chair": 90,
    "bottle": 25,
    "laptop": 20
}

def estimate_distance(name, bbox):
    x1, y1, x2, y2 = bbox
    pixel_height = max(1, y2 - y1)
    real_height = REAL_HEIGHT.get(name, 100)

    distance_cm = (real_height * FOCAL_LENGTH) / pixel_height
    return distance_cm / 100  # meters
