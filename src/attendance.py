import cv2
import os
import pandas as pd
from datetime import datetime

# Load Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Attendance file path
ATTENDANCE_DIR = "../attendance"
ATTENDANCE_FILE = "../attendance/attendance.csv"

# Create attendance directory if not exists
os.makedirs(ATTENDANCE_DIR, exist_ok=True)

# Create CSV file if not exists
if not os.path.exists(ATTENDANCE_FILE):
    df = pd.DataFrame(columns=["Name", "Date", "Time"])
    df.to_csv(ATTENDANCE_FILE, index=False)

def mark_attendance(name):
    now = datetime.now()
    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    df = pd.read_csv(ATTENDANCE_FILE)

    # Prevent duplicate attendance on same day
    if not df[(df["Name"] == name) & (df["Date"] == date)].empty:
        print(f"Attendance already marked for {name} today")
        return

    df.loc[len(df)] = [name, date, time]
    df.to_csv(ATTENDANCE_FILE, index=False)
    print(f"Attendance marked for {name}")

# Start webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not access webcam")
    exit()

name = input("Enter your name: ").strip()

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        mark_attendance(name)
        cap.release()
        cv2.destroyAllWindows()
        exit()

    cv2.imshow("Smart Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
