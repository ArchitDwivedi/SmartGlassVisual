import cv2
import time
from ultralytics import YOLO
from src.speaker import Speaker
speaker = Speaker(cooldown=2)


from src.navigator import get_direction
from src.depth import estimate_distance

# ---------- LOAD MODELS ----------
face_cascade = cv2.CascadeClassifier(
    "haarcascade_frontalface_default.xml"
)

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("model/lbph_face_model.yml")

# Load face label mapping
label_map = {}
with open("model/labels.txt", "r") as f:
    for line in f:
        k, v = line.strip().split(":")
        label_map[int(k)] = v

yolo = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

print("SMART GLASS SYSTEM STARTED (Press Q to quit)")

# ---------- STATE ----------
last_name = None
stable_count = 0

nothing_detected_count = 0
CLEAR_THRESHOLD = 15

prev_distances = {}
last_printed_state = None   # ⭐ key fix

while True:
    ret, frame = cap.read()
    if not ret:
        break

    h, w, _ = frame.shape
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    something_detected = False
    known_person = None
    unknown_person = False
    danger_detected = False
    face_boxes = []

    # ---------- FACE RECOGNITION ----------

#     archit_already_assigned = False

# for (x, y, fw, fh) in faces:
#     if fw < 120 or fh < 120:
#         continue

#     roi = gray[y:y+fh, x:x+fw]
#     roi = cv2.resize(roi, (200, 200))
#     roi = cv2.equalizeHist(roi)

#     label_id, confidence = recognizer.predict(roi)

#     name = "Unknown"
#     color = (0, 0, 255)

#     # 🔐 STRICT VALIDATION
#     if confidence < 95:
#         predicted_name = label_map.get(label_id, "Unknown")

#         # ❗ Allow Archit only ONCE per frame
#         if predicted_name == "Archit" and not archit_already_assigned:
#             name = "Archit"
#             archit_already_assigned = True
#             color = (0, 255, 0)

#     cv2.rectangle(frame, (x, y), (x+fw, y+fh), color, 2)
#     cv2.putText(frame, name, (x, y-10),
#                 cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

#     face_boxes.append((x, y, x+fw, y+fh, name))
#     something_detected = True




    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.2, minNeighbors=5, minSize=(80, 80)
    )

    for (x, y, fw, fh) in faces:
        if fw < 120 or fh < 120:
            continue

        roi = gray[y:y+fh, x:x+fw]
        roi = cv2.resize(roi, (200, 200))
        roi = cv2.equalizeHist(roi)

        label_id, confidence = recognizer.predict(roi)

        if confidence < 95:
            detected_name = label_map.get(label_id, "Unknown")
        else:
            detected_name = "Unknown"

        if detected_name == last_name:
            stable_count += 1
        else:
            stable_count = 0

        last_name = detected_name

        if stable_count >= 2 and detected_name != "Unknown":
            known_person = detected_name
            name = detected_name
            color = (0, 255, 0)
        else:
            name = "Unknown"
            color = (0, 0, 255)

        face_boxes.append((x, y, x+fw, y+fh, name))

        cv2.rectangle(frame, (x, y), (x+fw, y+fh), color, 2)
        cv2.putText(frame, name, (x, y-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

        something_detected = True

    # ---------- YOLO OBJECT DETECTION ----------
    results = yolo(frame, conf=0.4, verbose=False)

    last_distance = None
    last_direction = None

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            obj_name = yolo.names[cls]

            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cx, cy = (x1+x2)//2, (y1+y2)//2

            distance = estimate_distance(obj_name, [x1, y1, x2, y2])
            direction = get_direction(w, x1, x2)

            # Associate face with person
            person_name = obj_name
            if obj_name == "person":
                for fx1, fy1, fx2, fy2, fname in face_boxes:
                    if fx1 < cx < fx2 and fy1 < cy < fy2 and fname != "Unknown":
                        person_name = fname
                        known_person = fname
                        break
                else:
                    unknown_person = True

            # Speed
            current_time = time.time()
            obj_id = f"{person_name}_{cx}_{cy}"

            if obj_id in prev_distances:
                prev_distance, prev_time = prev_distances[obj_id]
                dt = current_time - prev_time
                if dt > 0 and (prev_distance - distance)/dt > 0.4:
                    danger_detected = True

            prev_distances[obj_id] = (distance, current_time)

            last_distance = distance
            last_direction = direction

            label = f"{person_name} {distance:.1f}m {direction}"
            cv2.rectangle(frame, (x1, y1), (x2, y2), (255,255,0), 2)
            cv2.putText(frame, label, (x1, y1-8),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255,255,0), 2)

            something_detected = True

    # ---------- PATH CLEAR ----------
    if not something_detected:
        nothing_detected_count += 1
    else:
        nothing_detected_count = 0

    path_clear = nothing_detected_count >= CLEAR_THRESHOLD

    # ---------- TERMINAL OUTPUT (STATE-BASED) ----------
    current_state = None
    message = None

    if danger_detected:
        current_state = "danger"
        message = "WARNING: Person approaching fast"

    elif known_person and last_distance:
        current_state = f"known_{known_person}"
        message = f"{known_person} is {last_distance:.1f} m away {last_direction}"

    elif unknown_person and last_distance:
        current_state = "unknown_person"
        message = f"Person is {last_distance:.1f} m away {last_direction}"

    elif path_clear:
        current_state = "clear"
        message = "Path is clear"

    if current_state and current_state != last_printed_state:
        print(message)
        speaker.speak(message)
        last_printed_state = current_state


    cv2.imshow("SMART GLASS VIEW", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
