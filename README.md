# 📸 Face Attendance System

A Python-based face recognition attendance system that automatically identifies students through a webcam and records attendance with date and time.

The system uses computer vision and face recognition technology to match faces stored in a face database. When a face is recognized successfully, the student's name and attendance time are automatically recorded into a spreadsheet.

---

# 🚀 Features

## 📷 Face Registration

- Captures student face images using a webcam
- Stores images in a structured dataset
- Creates a face database for recognition
- Supports adding multiple students

## 🧠 Face Recognition

- Detects faces in real-time using a webcam
- Extracts facial features using face recognition algorithms
- Matches detected faces with stored face encodings
- Displays the recognized student's name on screen

## 📝 Automatic Attendance

- Records attendance automatically after successful recognition
- Stores student name and timestamp
- Generates attendance reports in CSV format
- Prevents duplicate attendance marking during one session

---

# 🛠️ Technologies Used

- Python 3.11
- OpenCV
- face_recognition Library
- NumPy
- Pandas
- Computer Vision
- Webcam Processing

---

# 📂 Project Structure
face-attendance-system
│
├── src
│ │
│ ├── register_faces.py
│ ├── encode_faces.py
│ └── attendance_system.py
│
├── dataset
│ │
│ └── student_images
│ └── Wendy
│ ├── 0.jpg
│ ├── 1.jpg
│ └── ...
│
├── encodings
│ │
│ └── face_encodings.pkl
│
├── attendance
│ │
│ └── attendance.csv
│
├── screenshots
│ │
│ ├── face-recognition.png
│ └── attendance-record.png
│
├── requirements.txt
│
└── README.md


---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/WendyNicolaTomusoni/face-attendance-system.git