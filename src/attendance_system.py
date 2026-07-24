import cv2
import face_recognition
import pickle
import os
import pandas as pd
from datetime import datetime


# Load known faces
with open("encodings/face_encodings.pkl", "rb") as file:
    data = pickle.load(file)

known_encodings = data["encodings"]
known_names = data["names"]


# Attendance file
attendance_file = "attendance/attendance.csv"

if not os.path.exists("attendance"):
    os.makedirs("attendance")


if not os.path.exists(attendance_file):
    df = pd.DataFrame(columns=["Name", "Time"])
    df.to_csv(attendance_file, index=False)


marked_names = []


# Start camera
camera = cv2.VideoCapture(0)

print("Starting attendance system...")
print("Press Q to quit")


while True:

    ret, frame = camera.read()

    if not ret:
        break


    # Resize for faster processing
    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)

    rgb_frame = cv2.cvtColor(
        small_frame,
        cv2.COLOR_BGR2RGB
    )


    # Detect faces
    face_locations = face_recognition.face_locations(rgb_frame)

    face_encodings = face_recognition.face_encodings(
        rgb_frame,
        face_locations
    )


    for face_encoding, face_location in zip(
        face_encodings,
        face_locations
    ):

        matches = face_recognition.compare_faces(
            known_encodings,
            face_encoding
        )


        name = "Unknown"


        if True in matches:
            index = matches.index(True)
            name = known_names[index]


            if name not in marked_names:

                time_now = datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

                new_record = pd.DataFrame(
                    [[name, time_now]],
                    columns=["Name", "Time"]
                )

                new_record.to_csv(
                    attendance_file,
                    mode="a",
                    header=False,
                    index=False
                )

                marked_names.append(name)

                print(
                    f"Attendance marked for {name}"
                )


        # Display name
        top, right, bottom, left = face_location

        top *= 4
        right *= 4
        bottom *= 4
        left *= 4


        cv2.rectangle(
            frame,
            (left, top),
            (right, bottom),
            (0, 255, 0),
            2
        )


        cv2.putText(
            frame,
            name,
            (left, top - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,255,0),
            2
        )


    cv2.imshow(
        "Face Attendance System",
        frame
    )


    if cv2.waitKey(1) & 0xFF == ord("q"):
        break



camera.release()
cv2.destroyAllWindows()

print("Attendance system closed")