import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime


IMAGE_FOLDER = "Images"
ATTENDANCE_FILE = "attendance_log.csv"
WINDOW_NAME = "Smart Attendance System"
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
MATCH_THRESHOLD = 0.48
FRAME_SCALE = 0.20  

def load_known_faces(folder):
    images, names = [], []
    supported = ('.jpg', '.jpeg', '.png')
    for file in os.listdir(folder):
        if file.lower().endswith(supported):
            img_path = os.path.join(folder, file)
            img = cv2.imread(img_path)
            if img is not None:
                images.append(img)
                names.append(os.path.splitext(file)[0].replace('_', ' ').title())
    print(f"[INFO] Loaded {len(names)} face(s): {names}")
    return images, names


def encode_faces(images):
    encodings = []
    for i, img in enumerate(images):
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        enc = face_recognition.face_encodings(rgb)
        if enc:
            encodings.append(enc[0])
            print(f"[INFO] Encoded face {i+1}/{len(images)}")
        else:
            print(f"[WARN] No face found in image {i+1}, skipping.")
    return encodings


def mark_attendance(name, logged_today):
    if name in logged_today:
        return  

    if not os.path.exists(ATTENDANCE_FILE):
        with open(ATTENDANCE_FILE, 'w') as f:
            f.write("Name,Date,Time,Status\n")

    now = datetime.now()
    date_str = now.strftime('%Y-%m-%d')
    time_str = now.strftime('%H:%M:%S')

    with open(ATTENDANCE_FILE, 'a') as f:
        f.write(f"{name},{date_str},{time_str},Present\n")

    logged_today.add(name)
    print(f"[ATTENDANCE] Marked: {name} at {time_str}")


def draw_label(frame, name, face_loc, color):
    top, right, bottom, left = face_loc


    cv2.rectangle(frame, (left, top), (right, bottom), color, 2)


    label_bg_top = bottom + 5
    label_bg_bottom = bottom + 35
    cv2.rectangle(frame, (left, label_bg_top), (right, label_bg_bottom), color, cv2.FILLED)

    cv2.putText(frame, name,
                (left + 6, label_bg_bottom - 8),
                cv2.FONT_HERSHEY_DUPLEX, 0.65,
                (255, 255, 255), 1)


def draw_overlay(frame, total_marked):
    h, w = frame.shape[:2]
    timestamp = datetime.now().strftime('%Y-%m-%d  %H:%M:%S')

  
    cv2.rectangle(frame, (0, 0), (w, 45), (30, 30, 30), cv2.FILLED)
    cv2.putText(frame, f"Smart Attendance System  |  {timestamp}",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.65, (0, 220, 255), 1)


    cv2.rectangle(frame, (0, h - 40), (w, h), (30, 30, 30), cv2.FILLED)
    cv2.putText(frame, f"Total Marked Today: {total_marked}   |   Press 'Q' to Exit",
                (10, h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (200, 200, 200), 1)


images, class_names = load_known_faces(IMAGE_FOLDER)
known_encodings = encode_faces(images)
print("[INFO] Encoding complete. Starting camera...\n")

logged_today = set()

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, WINDOW_WIDTH)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, WINDOW_HEIGHT)

cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)
cv2.resizeWindow(WINDOW_NAME, WINDOW_WIDTH, WINDOW_HEIGHT)

while True:
    success, frame = cap.read()
    if not success:
        print("[ERROR] Failed to grab frame.")
        break

  
    small = cv2.resize(frame, (0, 0), fx=FRAME_SCALE, fy=FRAME_SCALE)
    small_rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

    face_locs = face_recognition.face_locations(small_rgb)
    face_encs = face_recognition.face_encodings(small_rgb, face_locs)

    scale = int(1 / FRAME_SCALE)

    for enc, loc in zip(face_encs, face_locs):
        distances = face_recognition.face_distance(known_encodings, enc)
        best_idx = np.argmin(distances) if len(distances) > 0 else -1

        if best_idx >= 0 and distances[best_idx] < MATCH_THRESHOLD:
            name = class_names[best_idx].upper()
            color = (0, 200, 80)  
            mark_attendance(name, logged_today)
        else:
            name = "UNKNOWN"
            color = (0, 60, 220)  

        top, right, bottom, left = [v * scale for v in loc]
        draw_label(frame, name, (top, right, bottom, left), color)

    draw_overlay(frame, len(logged_today))

    cv2.imshow(WINDOW_NAME, frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("[INFO] Exiting...")
        break

cap.release()
cv2.destroyAllWindows()
