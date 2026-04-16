import cv2
import os
import numpy as np

DATASET_PATH = "dataset"
MODEL_PATH = "model/lbph_face_model.yml"

face_cascade = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

faces = []
labels = []
label_map = {}
current_label = 0

print("Scanning dataset...")

for person_name in os.listdir(DATASET_PATH):
    person_dir = os.path.join(DATASET_PATH, person_name)

    if not os.path.isdir(person_dir):
        continue

    label_map[current_label] = person_name
    print(f"Label {current_label} → {person_name}")

    for img_name in os.listdir(person_dir):
        img_path = os.path.join(person_dir, img_name)
        img = cv2.imread(img_path)

        if img is None:
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces_detected = face_cascade.detectMultiScale(gray, 1.2, 5)

        for (x, y, w, h) in faces_detected:
            face_roi = gray[y:y+h, x:x+w]
            face_roi = cv2.resize(face_roi, (200, 200))

            faces.append(face_roi)
            labels.append(current_label)

    current_label += 1

if len(faces) == 0:
    print("❌ No faces found. Training aborted.")
    exit()

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.train(faces, np.array(labels))

os.makedirs("model", exist_ok=True)
recognizer.save(MODEL_PATH)

# Save label mapping
with open("model/labels.txt", "w") as f:
    for k, v in label_map.items():
        f.write(f"{k}:{v}\n")

print("✅ Training completed")
print("Model saved to:", MODEL_PATH)
