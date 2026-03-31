#  Smart Attendance System
### Face Recognition Based Automated Attendance using Python & OpenCV

---

##  Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [How It Works](#how-it-works)
- [Output](#output)
- [Troubleshooting](#troubleshooting)

---

## Overview

Smart Attendance System is a real-time face recognition-based attendance marking application. It uses a webcam to detect and identify faces, then automatically logs attendance into a CSV file with name, date, time, and status — eliminating the need for manual roll-calls.

---

##  Features

-  Real-time face detection and recognition via webcam
-  Automatic attendance marking with duplicate prevention
-  Logs Name, Date, Time, and Status (Present) to CSV
-  1280×720 HD display window with live info overlay
-  Live timestamp shown on screen
-  Green box for recognized faces, 🔴 Red box for unknown faces
-  Optimized frame scaling for faster processing



##  Requirements

| Package | Version | Purpose |
|---|---|---|
| Python | 3.7+ | Core language |
| opencv-python | 4.x | Video capture & display |
| face_recognition | 1.3.0+ | Face encoding & matching |
| numpy | 1.x | Array operations |
| cmake | Latest | Required by dlib |
| dlib | 19.x | Backend for face_recognition |

---

##  Installation

### 1. Clone or download the project

```bash
git clone https://github.com/heyharshu/compvision.git
cd compvision
```

### 2. Install dependencies

> **Note:** `face_recognition` requires `dlib`, which requires `cmake`. Install cmake first.

```bash
# Install cmake (if not installed)
pip install cmake

# Install dlib
pip install dlib

# Install remaining packages
pip install opencv-python face_recognition numpy
```

### 3. Add face images

Place clear, front-facing photos of individuals inside the `Images/` folder.

- Supported formats: `.jpg`, `.jpeg`, `.png`
- Name the file as the person's name (e.g., `Rahul_Sharma.jpg`)
- Underscores in filenames are auto-converted to spaces

```
Images/
├── Rahul_Sharma.jpg
├── Priya_Verma.png
└── Amit_Singh.jpg
```

---

##  Usage

```bash
python facereg.py
```

- The webcam will open in a **1280×720 window**
- Recognized faces are highlighted in **green** with their name
- Unknown faces are highlighted in **red** with "UNKNOWN"
- Press **`Q`** to exit

---

##  Configuration

All settings are at the top of `facereg.py` in the CONFIG block:

```python
IMAGE_FOLDER    = "Images"           # Path to known faces folder
ATTENDANCE_FILE = "attendance_log.csv"  # Output CSV file name
WINDOW_NAME     = "Smart Attendance System"
WINDOW_WIDTH    = 1280               # Display window width
WINDOW_HEIGHT   = 720                # Display window height
MATCH_THRESHOLD = 0.48               # Lower = stricter matching (0.0–1.0)
FRAME_SCALE     = 0.20               # Lower = faster but less accurate
```

---

##  How It Works

```
1. Load Images  →  Read all photos from Images/ folder
        ↓
2. Encode Faces  →  Generate 128-dimension face encodings
        ↓
3. Open Webcam  →  Capture live video frames
        ↓
4. Detect Faces  →  Locate faces in each frame (scaled for speed)
        ↓
5. Compare Faces  →  Match against known encodings using Euclidean distance
        ↓
6. Mark Attendance  →  Log to CSV if match found (once per session)
        ↓
7. Display Result  →  Show bounding boxes and name labels on screen
```

---

##  Output

Attendance is saved to `attendance_log.csv`:

```
Name,Date,Time,Status
RAHUL SHARMA,2025-06-01,09:15:32,Present
PRIYA VERMA,2025-06-01,09:17:04,Present
```

- Each person is marked **only once per session**
- File is created automatically if it doesn't exist
- New records are appended on each run

---

##  Troubleshooting

| Issue | Solution |
|---|---|
| Webcam not opening | Check camera index in `cv2.VideoCapture(0)` — try `1` or `2` |
| No face found in image | Use a clear, front-facing photo with good lighting |
| dlib installation fails | Install Visual Studio Build Tools (Windows) or `build-essential` (Linux) |
| Face not recognized | Lower `MATCH_THRESHOLD` slightly (e.g., `0.50`) |
| Slow performance | Increase `FRAME_SCALE` reduction (e.g., `0.15`) |

---

##  Authors
Harsh Gupta
23BAI10916
VIT Bhopal University
Developed as an academic project.  
Feel free to fork, improve, and use for your own attendance management needs.

---

## License

This project is intended for educational purposes.
